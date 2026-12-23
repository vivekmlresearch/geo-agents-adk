"""Shared areas, validation and map-layer state."""
AREAS = {
    "central_london": (51.5155, -0.0922),
    "westminster": (51.4975, -0.1357),
    "canary_wharf": (51.5054, -0.0235),
    "shoreditch": (51.5265, -0.0798),
    "manhattan_midtown": (40.7549, -73.9840),
    "san_francisco": (37.7793, -122.4193),
}


def resolve_area(area: str) -> tuple:
    key = area.strip().lower().replace(" ", "_")
    if key not in AREAS:
        raise ValueError(f"Unknown area {area!r}. Known areas: {', '.join(sorted(AREAS))}")
    return AREAS[key]


def bounded(value, low, high):
    return max(low, min(high, value))


def add_layer(tool_context, kind: str, features: list) -> None:
    """One state key per layer, so parallel tool calls do not overwrite each other."""
    if tool_context is not None:
        tool_context.state[f"layer_{kind}"] = features


def collect_layers(state) -> dict:
    """Gather layers, replacing imagery pins with their inspected versions."""
    data = state.to_dict() if hasattr(state, "to_dict") else dict(state)
    layers = {k[6:]: v for k, v in data.items() if k.startswith("layer_") and v}
    if "imagery" in layers:
        layers["imagery"] = [data.get(f"pin_{p['properties']['observation_id']}", p)
                             for p in layers["imagery"]]
    return layers


def feature(geometry: dict, **props) -> dict:
    return {"type": "Feature", "geometry": geometry, "properties": props}
