import os

from nbapicks import leans as LN
from nbapicks.config import load as load_config
from nbapicks.sources import oddsapi

CFG = os.path.join(os.path.dirname(os.path.dirname(__file__)), "config", "nbapicks.yaml")


def test_price_edge_uses_median_of_other_books_and_needs_enough_books():
    q = {"fanduel": {"over": 120, "under": -150},
         "draftkings": {"over": -110, "under": -110},       # fair 0.50
         "pinnacle": {"over": -105, "under": -115},         # fair ~0.488
         "betmgm": {"over": -120, "under": 100}}            # fair ~0.522
    e = oddsapi.price_edge(q, "over")
    assert e["books"] == 3 and abs(e["fair"] - 0.5) < 1e-9 and abs(e["edge"] - (0.5 * 2.2 - 1)) < 1e-9
    assert oddsapi.price_edge({"fanduel": q["fanduel"], "draftkings": q["draftkings"]}, "over") is None
    assert oddsapi.price_edge({k: v for k, v in q.items() if k != "fanduel"}, "over") is None


def test_parse_prop_quotes_keys_by_player_stat_line():
    d = {"bookmakers": [{"key": "pinnacle", "markets": [{"key": "player_rebounds", "outcomes": [
        {"name": "Over", "description": "P.J. Washington Jr.", "point": 7.5, "price": -110},
        {"name": "Under", "description": "P.J. Washington Jr.", "point": 7.5, "price": -110}]}]}]}
    assert oddsapi.parse_prop_quotes(d) == {"pj washington|reb|7.5": {"pinnacle": {"over": -110, "under": -110}}}


def _pred(pid, game, side="over", prob=0.55):
    return dict(market="prop", category="straight", selection=side, game_id=game, player_id=pid, player_name=f"P{pid}",
                stat="reb", line=5.5, prob=prob, price_dec=1.9, decision="eligible", inputs="{}")


def test_price_edge_rule_picks_by_edge_not_model_and_respects_limits():
    cfg = load_config(CFG)
    assert cfg["leans"]["rule"] == "price_edge"
    edges = {"1": 0.08, "2": 0.05, "3": 0.01, "4": 0.06, "5": 0.30}

    def quote(p):
        e = edges[p["player_id"]]
        return dict(price_american=110, price_dec=2.1, fair=(1 + e) / 2.1, books=3, edge=e)
    preds = [_pred("1", "g1", prob=0.40), _pred("2", "g2", prob=0.90), _pred("3", "g3"), _pred("4", "g1"), _pred("5", "g4")]
    out = LN.pick_leans(preds, cfg, "2026-12-07", "2026-12-07T00:00:00Z", quote=quote)
    # 3: edge under min_edge; 5: implausibly large; 4: second pick in game g1
    assert [l["player_id"] for l in out] == ["1", "2"]
    assert out[0]["source"] == "price_edge" and out[0]["book"] == "FanDuel" and out[0]["price_american"] == 110


def test_without_quotes_the_model_rule_still_runs():
    cfg = load_config(CFG)
    out = LN.pick_leans([_pred("1", "g1", prob=0.7)], cfg, "2026-12-07", "2026-12-07T00:00:00Z", quote=None)
    assert all(l["source"] != "price_edge" for l in out)
