---
name: bigquery-geospatial
description: H3 resolution, radius and spatial filter choice for Places density questions.
---

1. Resolution 8 for city-wide, 9 for neighbourhood (default), 10 for street level.
2. Radius 1500 m unless the user says otherwise.
3. Call places_density, then render_map.
4. State that cells under the aggregation threshold are hidden, not zero.
