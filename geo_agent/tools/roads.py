"""Roads Management Insights: congestion and reliability."""
import json

from ..config import settings
from . import bq, demo_data
from .common import add_layer, bounded, feature, resolve_area

METRICS = ("tti", "lottr", "delay_seconds")


def congestion_sql(dataset: str) -> str:
    return f"""
WITH t AS (
  SELECT selected_route_id, display_name, route_geometry,
         duration_in_seconds AS d, static_duration_in_seconds AS s, record_time
  FROM {bq.table(dataset, "historical_travel_time")}
  WHERE record_time >= TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL @days DAY)
    AND static_duration_in_seconds > 0
    AND ST_DWITHIN(route_geometry, ST_GEOGPOINT(@lng, @lat), @radius_m)
    AND (NOT @peak_only OR EXTRACT(HOUR FROM record_time AT TIME ZONE @tz) IN (7, 8, 9, 16, 17, 18))
)
SELECT selected_route_id,
       ANY_VALUE(display_name) AS name,
       ST_ASGEOJSON(ANY_VALUE(route_geometry)) AS geo,
       SAFE_DIVIDE(SUM(d), SUM(s)) AS tti,
       SAFE_DIVIDE(APPROX_QUANTILES(d, 100)[OFFSET(80)],
                   APPROX_QUANTILES(d, 100)[OFFSET(50)]) AS lottr,
       AVG(d - s) AS delay_seconds,
       COUNT(*) AS samples
FROM t
GROUP BY selected_route_id"""


def severity_color(metric: str, value: float) -> str:
    low, high = {"tti": (1.15, 1.4), "lottr": (1.25, 1.5), "delay_seconds": (60, 180)}[metric]
    return "#188038" if value < low else "#f9ab00" if value < high else "#d93025"


def road_congestion(area: str, metric: str = "tti", peak_only: bool = True,
                    days: int = 28, radius_m: int = 2000, tool_context=None) -> dict:
    """Rank monitored road corridors near an area by a congestion metric.

    Args:
        area: Named area.
        metric: tti (congestion), lottr (reliability) or delay_seconds.
        peak_only: Restrict to 07-10 and 16-19 local time.
        days: Look-back window (1-90).
        radius_m: Search radius in metres (100-10000).
    """
    if metric not in METRICS:
        raise ValueError(f"metric must be one of {METRICS}")
    lat, lng = resolve_area(area)
    days = bounded(int(days), 1, 90)
    radius_m = bounded(int(radius_m), 100, 10000)
    cfg = settings()
    if cfg.demo:
        routes = [{"selected_route_id": i, "name": n, "tti": t, "lottr": l,
                   "delay_seconds": round((t - 1) * 420, 1), "samples": 0,
                   "geometry": {"type": "LineString", "coordinates": line}}
                  for i, n, t, l, line in demo_data.corridors(lat, lng)]
    else:
        rows = bq.run(congestion_sql(cfg.roads_dataset), {
            "lat": lat, "lng": lng, "radius_m": radius_m, "days": days,
            "peak_only": bool(peak_only), "tz": cfg.timezone})
        routes = [{**r, "geometry": json.loads(r["geo"])} for r in rows]
    routes = sorted((r for r in routes if r[metric] is not None), key=lambda r: -r[metric])
    add_layer(tool_context, "roads", [
        feature(r["geometry"], label=f"{r['name']}: {metric}={r[metric]:.2f}",
                color=severity_color(metric, r[metric])) for r in routes])
    keep = ("selected_route_id", "name", "tti", "lottr", "delay_seconds", "samples")
    return {
        "status": "success", "data_source": "synthetic_demo" if cfg.demo else "bigquery",
        "metric": metric, "routes": len(routes),
        "worst": [{k: r[k] for k in keep} for r in routes[:5]],
    }
