"""Render collected layers on Google Maps (Maps JavaScript API)."""
import json
import os
import re
from pathlib import Path

from ..config import settings
from .common import collect_layers

TEMPLATE = Path(__file__).with_name("map_template.html")


def build_html(title: str, layers: dict, api_key: str = "", demo: bool = False) -> str:
    data = json.dumps({"title": title, "layers": layers, "key": api_key, "demo": demo})
    # Stop data from closing the <script> element.
    return TEMPLATE.read_text().replace("__DATA__", data.replace("<", "\\u003c"))


async def render_map(title: str, tool_context=None) -> dict:
    """Draw every layer gathered so far (H3 cells, corridors, image pins) on a Google map.

    Args:
        title: Short map title.
    """
    layers = collect_layers(tool_context.state) if tool_context else {}
    if not layers:
        return {"status": "error", "error_message": "No layers yet. Run a data tool first."}
    cfg = settings()
    html = build_html(title, layers, cfg.maps_key, cfg.demo)
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:50] or "map"
    out = Path(os.getenv("GEO_OUTPUT_DIR", "outputs")) / f"{slug}.html"
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html)
    except OSError:  # read-only runtime: the artifact below is still saved
        out = Path(f"{slug}.html")
    if tool_context is not None and hasattr(tool_context, "save_artifact"):
        from google.genai import types
        await tool_context.save_artifact(
            f"{slug}.html", types.Part.from_bytes(data=html.encode(), mime_type="text/html"))
    return {"status": "success", "file": str(out), "layers": {k: len(v) for k, v in layers.items()}}
