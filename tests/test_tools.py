import asyncio
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "evals")]

from geo_agent.tools import bq, imagery, mapping, places, rag, roads  # noqa: E402
import build_evalset  # noqa: E402
import score_trajectories as score  # noqa: E402


class Ctx:
    def __init__(self):
        self.state = {}


@pytest.fixture(autouse=True)
def demo(monkeypatch, tmp_path):
    monkeypatch.setenv("GEO_AGENT_DEMO", "1")
    monkeypatch.setenv("GOOGLE_CLOUD_PROJECT", "p")
    monkeypatch.delenv("GOOGLE_MAPS_API_KEY", raising=False)
    monkeypatch.chdir(tmp_path)


def test_three_layers_render():
    ctx = Ctx()
    places.places_density("central london", "cafe", tool_context=ctx)
    roads.road_congestion("westminster", tool_context=ctx)
    found = imagery.find_assets("shoreditch", "road_sign", limit=99, tool_context=ctx)
    assert found["count"] == 20
    result = asyncio.run(mapping.render_map("My Map!", tool_context=ctx))
    assert result["layers"]["roads"] == 4
    assert "Synthetic demo data" in Path(result["file"]).read_text()


def test_map_without_layers_is_an_error():
    assert asyncio.run(mapping.render_map("x", tool_context=Ctx()))["status"] == "error"


def test_html_escapes_script_break():
    assert "</script><b>" not in mapping.build_html("</script><b>", {})


def test_bad_inputs_rejected():
    with pytest.raises(ValueError):
        places.places_density("atlantis", "cafe")
    with pytest.raises(ValueError):
        roads.road_congestion("westminster", metric="speed")
    with pytest.raises(ValueError):
        bq.table("x`; DROP TABLE y", "places")


def test_sql_is_parameterised_and_thresholded():
    sql = places.density_sql("places_insights___gb")
    assert "WITH AGGREGATION_THRESHOLD" in sql and "@place_type" in sql
    assert "@peak_only" in roads.congestion_sql("ds")


def test_rag_is_domain_isolated():
    assert {r["source"] for r in rag.search_roads_knowledge("TTI congestion")["results"]} == {"metrics.md"}


def test_skills_are_well_formed():
    for folder in (ROOT / "geo_agent" / "skills").iterdir():
        head = (folder / "SKILL.md").read_text().split("---")[1]
        assert f"name: {folder.name}" in head and "description:" in head


def test_evalset_is_current_and_scorer_works():
    saved = json.loads((ROOT / "evals" / "geo.evalset.json").read_text())
    assert saved == build_evalset.build()
    assert score.in_order(["a", "c"], ["a", "b", "c"])
    assert not score.in_order(["c", "a"], ["a", "b", "c"])
