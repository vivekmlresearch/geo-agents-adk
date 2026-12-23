"""Environment-driven settings. Nothing secret is hard-coded."""
import os
from dataclasses import dataclass


def _env(name: str, default: str = "") -> str:
    return os.getenv(name, default).strip()


@dataclass(frozen=True)
class Settings:
    demo: bool
    project: str
    model: str
    places_dataset: str
    roads_dataset: str
    imagery_dataset: str
    maps_key: str
    max_bytes: int
    timezone: str
    search_location: str

    def data_store(self, domain: str) -> str:
        return _env(f"RAG_DATASTORE_{domain.upper()}")


def settings() -> Settings:
    return Settings(
        demo=_env("GEO_AGENT_DEMO", "1") == "1",
        project=_env("GOOGLE_CLOUD_PROJECT"),
        model=_env("GEMINI_MODEL", "gemini-flash-latest"),
        places_dataset=_env("PLACES_DATASET", "places_insights___gb"),
        roads_dataset=_env("ROADS_DATASET"),
        imagery_dataset=_env("IMAGERY_DATASET", "imagery_insights___us"),
        maps_key=_env("GOOGLE_MAPS_API_KEY"),
        max_bytes=int(_env("BQ_MAX_BYTES", str(20 * 10**9))),
        timezone=_env("LOCAL_TIMEZONE", "Europe/London"),
        search_location=_env("RAG_LOCATION", "global"),
    )
