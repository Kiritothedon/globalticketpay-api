#!/usr/bin/env bash
# GlobalTicketPay API examples with curl.
# Usage: GTP_API_KEY=gtp_live_xxx ./examples/curl.sh
set -euo pipefail

BASE_URL="${GTP_BASE_URL:-https://www.globalticketpay.com/api/v1}"

echo "== Status (public) =="
curl -s "$BASE_URL/status"; echo

echo "== List jurisdictions, first 3 (public) =="
curl -s "$BASE_URL/jurisdictions?limit=3"; echo

echo "== One jurisdiction (public) =="
curl -s "$BASE_URL/jurisdictions/bexar"; echo

echo "== List Georgia jurisdictions (public) =="
curl -s "$BASE_URL/jurisdictions?state=GA"; echo

echo "== Lookup (requires GTP_API_KEY) =="
if [ -n "${GTP_API_KEY:-}" ]; then
  curl -s -X POST "$BASE_URL/lookup" \
    -H "Authorization: Bearer $GTP_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{"jurisdictions":["bexar","shavano"],"driver_license":"12345678","state":"TX"}'
  echo

  echo "== Georgia lookup (Atlanta + Fulton traffic) =="
  curl -s -X POST "$BASE_URL/lookup" \
    -H "Authorization: Bearer $GTP_API_KEY" \
    -H "Content-Type: application/json" \
    -d '{"jurisdictions":["atlanta","fultongastatecourttraffic"],"driver_license":"060027360","state":"GA"}'
  echo
else
  echo "Set GTP_API_KEY to run the authenticated lookup example."
fi
