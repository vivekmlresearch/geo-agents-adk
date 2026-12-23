#!/usr/bin/env bash
# Usage: scripts/deploy.sh agent_engine|cloud_run
set -euo pipefail
: "${GOOGLE_CLOUD_PROJECT:?}"
REGION="${REGION:-us-central1}"
case "${1:-agent_engine}" in
  agent_engine)
    adk deploy agent_engine --project "$GOOGLE_CLOUD_PROJECT" --region "$REGION" \
      --display_name geo-agent --otel_to_cloud geo_agent ;;
  cloud_run)
    adk deploy cloud_run --project "$GOOGLE_CLOUD_PROJECT" --region "$REGION" \
      --service_name geo-agent --otel_to_cloud --with_ui geo_agent ;;
  *) echo "Unknown target $1" >&2; exit 1 ;;
esac
