"""Street View Insights: asset lookup plus structured Gemini vision inspection."""
import base64
import json

from ..config import settings
from . import bq, demo_data
from .common import add_layer, bounded, feature, resolve_area

ASSET_TYPES = {"utility_pole": "ASSET_CLASS_UTILITY_POLE", "road_sign": "ASSET_CLASS_ROAD_SIGN"}
TASKS = {
    "pole_audit": "Audit the utility pole: material, condition, lean, attachments.",
    "sign_legibility": "Assess the road sign: legibility, damage, obstruction.",
    "vegetation": "Assess vegetation encroaching on the asset or its wires.",
    "surface_material": "Identify road and pavement surface materials and defects.",
}
REPORT_SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "material": {"type": "STRING"},
        "condition": {"type": "STRING", "enum": ["Healthy", "Leaning", "Damaged", "Obstructed", "Unclear"]},
        "severity": {"type": "STRING", "enum": ["None", "Mild", "Moderate", "Severe"]},
        "observations": {"type": "ARRAY", "items": {"type": "STRING"}},
        "confidence": {"type": "NUMBER"},
    },
    "required": ["condition", "severity", "observations", "confidence"],
}


def observations_sql(dataset: str, where: str) -> str:
    return f"""
SELECT observation_id, asset_type, gcs_uri, map_url,
       location.latitude AS lat, location.longitude AS lng
FROM {bq.table(dataset, "cropped_observations_latest")}
WHERE {where}
LIMIT @limit"""


def find_assets(area: str, asset_type: str, limit: int = 10, radius_m: int = 1500,
                tool_context=None) -> dict:
    """Find Street View asset observations near a named area.

    Args:
        area: Named area.
        asset_type: utility_pole or road_sign.
        limit: Maximum observations (1-20).
        radius_m: Search radius in metres (50-5000).
    """
    if asset_type not in ASSET_TYPES:
        raise ValueError(f"asset_type must be one of {tuple(ASSET_TYPES)}")
    lat, lng = resolve_area(area)
    limit = bounded(int(limit), 1, 20)
    cfg = settings()
    if cfg.demo:
        rows = list(demo_data.assets(lat, lng, ASSET_TYPES[asset_type], limit))
    else:
        where = ("asset_type = @asset_type AND ST_DWITHIN(ST_GEOGPOINT(location.longitude, "
                 "location.latitude), ST_GEOGPOINT(@lng, @lat), @radius_m)")
        rows = bq.run(observations_sql(cfg.imagery_dataset, where), {
            "asset_type": ASSET_TYPES[asset_type], "lat": lat, "lng": lng,
            "radius_m": bounded(int(radius_m), 50, 5000), "limit": limit})
    add_layer(tool_context, "imagery", [_pin(r) for r in rows])
    return {
        "status": "success", "data_source": "synthetic_demo" if cfg.demo else "bigquery",
        "count": len(rows),
        "observations": [{k: r.get(k) for k in ("observation_id", "lat", "lng", "map_url")} for r in rows],
    }


def _pin(row: dict, report: dict = None, image: str = None) -> dict:
    label = row["observation_id"]
    if report:
        label += f": {report['condition']} ({report['severity']})"
    return feature({"type": "Point", "coordinates": [row["lng"], row["lat"]]},
                   label=label, link=row.get("map_url"), image=image,
                   observation_id=row["observation_id"])


def inspect_asset(observation_id: str, task: str, tool_context=None) -> dict:
    """Run a structured Gemini vision inspection on one observation image.

    Args:
        observation_id: Id returned by find_assets.
        task: pole_audit, sign_legibility, vegetation or surface_material.
    """
    if task not in TASKS:
        raise ValueError(f"task must be one of {tuple(TASKS)}")
    cfg = settings()
    if cfg.demo:
        return {"status": "success", "data_source": "synthetic_demo", "observation_id": observation_id,
                "report": {"condition": "Unclear", "severity": "None", "confidence": 0.0,
                           "observations": ["Demo mode: no image was inspected."]}}

    from google import genai
    from google.cloud import storage
    from google.genai import types

    rows = bq.run(observations_sql(cfg.imagery_dataset, "observation_id = @oid"),
                  {"oid": observation_id, "limit": 1})
    if not rows:
        return {"status": "error", "error_message": f"No observation {observation_id}"}
    row = rows[0]
    bucket, _, name = row["gcs_uri"].removeprefix("gs://").partition("/")
    image = storage.Client(project=cfg.project).bucket(bucket).blob(name).download_as_bytes()
    response = genai.Client().models.generate_content(
        model=cfg.model,
        contents=[types.Part.from_bytes(data=image, mime_type="image/jpeg"),
                  TASKS[task] + " Report only what is visible. Use Unclear if unsure."],
        config=types.GenerateContentConfig(
            response_mime_type="application/json", response_schema=REPORT_SCHEMA),
    )
    report = json.loads(response.text)
    if tool_context is not None:
        thumb = None
        if len(image) < 200_000:
            thumb = "data:image/jpeg;base64," + base64.b64encode(image).decode()
        tool_context.state[f"pin_{observation_id}"] = _pin(row, report, thumb)
    return {"status": "success", "data_source": "bigquery+gemini",
            "observation_id": observation_id, "report": report}
