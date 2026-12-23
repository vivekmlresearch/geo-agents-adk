"""Domain-isolated retrieval: one Agent Search data store per domain.

Without a configured data store, falls back to keyword search over
geo_agent/knowledge/<domain>, so each agent still sees only its own domain.
"""
import re
from pathlib import Path

from ..config import settings

KNOWLEDGE = Path(__file__).resolve().parent.parent / "knowledge"


def _local(domain: str, query: str) -> list:
    words = set(re.findall(r"[a-z0-9]{3,}", query.lower()))
    scored = []
    for path in sorted((KNOWLEDGE / domain).glob("*.md")):
        for chunk in path.read_text().split("\n\n"):
            score = sum(w in chunk.lower() for w in words)
            if score:
                scored.append((score, path.name, chunk.strip()))
    return [{"source": s, "text": t} for _, s, t in sorted(scored, key=lambda x: -x[0])[:4]]


def _search(domain: str, query: str) -> dict:
    cfg = settings()
    store = cfg.data_store(domain)
    if cfg.demo or not store:
        return {"status": "success", "backend": "local", "results": _local(domain, query)}

    from google.cloud import discoveryengine_v1 as de

    options = None
    if cfg.search_location != "global":
        options = {"api_endpoint": f"{cfg.search_location}-discoveryengine.googleapis.com"}
    client = de.SearchServiceClient(client_options=options)
    serving = (f"projects/{cfg.project}/locations/{cfg.search_location}/collections/"
               f"default_collection/dataStores/{store}/servingConfigs/default_search")
    response = client.search(de.SearchRequest(
        serving_config=serving, query=query, page_size=4,
        content_search_spec=de.SearchRequest.ContentSearchSpec(
            extractive_content_spec=de.SearchRequest.ContentSearchSpec.ExtractiveContentSpec(
                max_extractive_answer_count=2))))
    results = [type(r).to_dict(r).get("document", {}).get("derived_struct_data", {})
               for r in list(response.results)[:4]]
    return {"status": "success", "backend": "agent_search", "results": results}


def search_places_knowledge(query: str) -> dict:
    """Search Places Insights documentation and verified SQL notes."""
    return _search("places", query)


def search_roads_knowledge(query: str) -> dict:
    """Search Roads Management Insights metric definitions and schema notes."""
    return _search("roads", query)


def search_imagery_knowledge(query: str) -> dict:
    """Search Street View Insights schema and inspection notes."""
    return _search("imagery", query)
