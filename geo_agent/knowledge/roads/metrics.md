TTI (Travel Time Index) = duration_in_seconds / static_duration_in_seconds. 1.0 is free flow. Use it for "how congested" and "bottleneck" questions.

LOTTR (Level of Travel Time Reliability) = P80 duration / P50 duration. Use it for "unreliable" or "unpredictable" questions.

Delay per trip = duration_in_seconds - static_duration_in_seconds, in seconds.

historical_travel_time columns: selected_route_id, display_name, record_time, duration_in_seconds, static_duration_in_seconds, route_geometry. Only routes you registered in Roads Selection API appear.
