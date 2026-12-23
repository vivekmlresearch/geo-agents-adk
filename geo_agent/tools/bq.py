"""Parameterised, cost-capped BigQuery access."""
import re

from ..config import settings

_IDENT = re.compile(r"^[A-Za-z0-9_\-]+(\.[A-Za-z0-9_\-]+)?$")


def table(dataset: str, name: str) -> str:
    """Fully-qualified table id. Identifiers cannot be query parameters, so validate."""
    cfg = settings()
    if not dataset or not _IDENT.match(dataset):
        raise ValueError(f"Invalid or missing dataset: {dataset!r}. Check your .env file.")
    prefix = dataset if "." in dataset else f"{cfg.project}.{dataset}"
    return f"`{prefix}.{name}`"


def run(sql: str, params: dict) -> list:
    from google.cloud import bigquery

    cfg = settings()
    kinds = {bool: "BOOL", int: "INT64", float: "FLOAT64", str: "STRING"}
    job_config = bigquery.QueryJobConfig(
        query_parameters=[
            bigquery.ScalarQueryParameter(k, kinds[type(v)], v) for k, v in params.items()
        ],
        maximum_bytes_billed=cfg.max_bytes,
        labels={"app": "geo-agent"},
    )
    client = bigquery.Client(project=cfg.project or None)
    return [dict(r) for r in client.query(sql, job_config=job_config).result()]
