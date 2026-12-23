#!/usr/bin/env bash
# Create one Agent Search data store per domain and import its knowledge folder.
set -euo pipefail
: "${GOOGLE_CLOUD_PROJECT:?}" "${BUCKET:?set BUCKET to a Cloud Storage bucket name}"
API="https://discoveryengine.googleapis.com/v1/projects/$GOOGLE_CLOUD_PROJECT/locations/global/collections/default_collection"
auth=(-H "Authorization: Bearer $(gcloud auth print-access-token)" -H "X-Goog-User-Project: $GOOGLE_CLOUD_PROJECT" -H "Content-Type: application/json")
gcloud services enable discoveryengine.googleapis.com --project "$GOOGLE_CLOUD_PROJECT"
for domain in places roads imagery; do
  id="geo-$domain"
  # Agent Search does not ingest .md, so upload as .txt
  for f in geo_agent/knowledge/$domain/*.md; do
    gcloud storage cp "$f" "gs://$BUCKET/$id/$(basename "${f%.md}").txt"
  done
  curl -sS --fail-with-body -X POST "${auth[@]}" "$API/dataStores?dataStoreId=$id" \
    -d "{\"displayName\":\"$id\",\"industryVertical\":\"GENERIC\",\"solutionTypes\":[\"SOLUTION_TYPE_SEARCH\"],\"contentConfig\":\"CONTENT_REQUIRED\"}"
  sleep 30
  curl -sS --fail-with-body -X POST "${auth[@]}" "$API/dataStores/$id/branches/default_branch/documents:import" \
    -d "{\"gcsSource\":{\"inputUris\":[\"gs://$BUCKET/$id/*.txt\"],\"dataSchema\":\"content\"}}"
  echo "RAG_DATASTORE_${domain^^}=$id"
done
echo "Note: extractive answers require Enterprise edition search features."
