"""Build the three map layers from synthetic data. No cloud account or model needed."""
import asyncio
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ["GEO_AGENT_DEMO"] = "1"

from geo_agent.tools import imagery, mapping, places, roads  # noqa: E402
from geo_agent.tools.common import collect_layers  # noqa: E402


class Ctx:
    def __init__(self):
        self.state = {}


ctx = Ctx()
places.places_density("central_london", "restaurant", tool_context=ctx)
roads.road_congestion("central_london", tool_context=ctx)
imagery.find_assets("central_london", "road_sign", tool_context=ctx)
# No API key is ever embedded in the published page.
Path("docs/index.html").write_text(
    mapping.build_html("Geo Agent: Central London", collect_layers(ctx.state), demo=True))
print("Wrote docs/index.html with", {k: len(v) for k, v in collect_layers(ctx.state).items()})
