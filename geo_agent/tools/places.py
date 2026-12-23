"""Places Insights: H3 density grids."""
import json

from ..config import settings
from . import bq, demo_data
from .common import add_layer, bounded, feature, resolve_area


def density_sql(dataset: str) -> str:
    return f"""
SELECT h3_index, n, ST_ASGEOJSON(`carto-os.carto.H3_BOUNDARY`(h3_index)) AS geo
FROM (
  SELECT WITH AGGREGATION_THRESHOLD
    `carto-os.carto.H3_FROMGEOGPOINT`(point, @resolution) AS h3_index,
    COUNT(*) AS n
  FROM {bq.table(dataset, "places")}
  WHERE ST_DWITHIN(point, ST_GEOGPOINT(@lng, @lat), @radius_m)
    AND @place_type IN UNNEST(types)
    AND business_status = 'OPERATIONAL'
  GROUP BY h3_index
)
ORDER BY n DESC
LIMIT 500"""


def places_density(area: str, place_type: str, radius_m: int = 1500,
                   resolution: int = 9, tool_context=None) -> dict:
    """Count operational places of one type per H3 cell around a named area.

    Args:
        area: Named area, e.g. central_london, shoreditch, canary_wharf.
        place_type: Google Maps place type, e.g. restaurant, cafe, pharmacy.
        radius_m: Search radius in metres (100-5000).
        resolution: H3 resolution (7-10).
    """
    lat, lng = resolve_area(area)
    radius_m = bounded(int(radius_m), 100, 5000)
    resolution = bounded(int(resolution), 7, 10)
    cfg = settings()
    if cfg.demo:
        cells = [(i, {"type": "Polygon", "coordinates": [ring]}, n)
                 for i, ring, n in demo_data.hexagons(lat, lng)]
    else:
        rows = bq.run(density_sql(cfg.places_dataset), {
            "lat": lat, "lng": lng, "radius_m": radius_m,
            "resolution": resolution, "place_type": place_type})
        cells = [(r["h3_index"], json.loads(r["geo"]), r["n"]) for r in rows]
    peak = max((n for *_, n in cells), default=1)
    features = [feature(g, label=f"{n} {place_type}", intensity=round(n / peak, 3), cell=i)
                for i, g, n in cells]
    add_layer(tool_context, "places", features)
    top = sorted(cells, key=lambda c: -c[2])[:5]
    return {
        "status": "success", "data_source": "synthetic_demo" if cfg.demo else "bigquery",
        "cells": len(cells), "total": sum(c[2] for c in cells),
        "top_cells": [{"cell": i, "count": n} for i, _, n in top],
    }
