"""SYNTHETIC data so the system runs without a Geospatial Analytics subscription.

Nothing here is real Google Maps data.
"""
import math
import random


def hexagons(lat: float, lng: float, rings: int = 3, size: float = 0.0022):
    rng = random.Random(f"{lat:.4f},{lng:.4f}")
    k = math.cos(math.radians(lat))
    for q in range(-rings, rings + 1):
        for r in range(max(-rings, -q - rings), min(rings, -q + rings) + 1):
            cx = lng + size * 1.5 * q / k
            cy = lat + size * math.sqrt(3) * (r + q / 2)
            ring = [
                [cx + size * math.cos(math.radians(60 * i)) / k,
                 cy + size * math.sin(math.radians(60 * i))]
                for i in range(7)
            ]
            distance = max(abs(q), abs(r), abs(q + r))
            yield f"demo-{q}-{r}", ring, max(5, int(60 / (1 + distance) + rng.randint(0, 9)))


def corridors(lat: float, lng: float):
    for i, (name, tti, lottr) in enumerate(
        [("Demo North Corridor", 1.62, 1.71), ("Demo East Link", 1.28, 1.33),
         ("Demo River Road", 1.08, 1.12), ("Demo West Approach", 1.44, 1.52)]
    ):
        a = math.radians(45 + 90 * i)
        line = [[lng + 0.004 * s * math.cos(a) + 0.001 * math.sin(s),
                 lat + 0.0025 * s * math.sin(a)] for s in range(1, 6)]
        yield f"demo-route-{i}", name, tti, lottr, line


def assets(lat: float, lng: float, asset_type: str, limit: int):
    rng = random.Random(f"{lat:.4f},{asset_type}")
    for i in range(limit):
        yield {
            "observation_id": f"demo-obs-{i:03d}",
            "asset_type": asset_type,
            "lat": lat + rng.uniform(-0.008, 0.008),
            "lng": lng + rng.uniform(-0.012, 0.012),
        }
