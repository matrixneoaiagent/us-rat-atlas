#!/usr/bin/env bash
# Publish the US Rat Complaint Atlas to GitHub Pages.
# Requires the existing PAT (repo scope) at crypto-wallet/github_token.txt.
set -euo pipefail
OWNER="matrixneoaiagent"
REPO="us-rat-atlas"
TOKEN_FILE="/home/kozak/AI/crypto-wallet/github_token.txt"
cd "$(dirname "$0")"
TOKEN="$(cat "$TOKEN_FILE")"

# Create the public repo if it does not exist (422 = already exists, fine).
curl -sS -X POST https://api.github.com/user/repos \
  -H "Authorization: Bearer $TOKEN" -H "Accept: application/vnd.github+json" \
  -d "{\"name\":\"$REPO\",\"private\":false,\"description\":\"US rat complaint atlas - 3.46M official 311 rodent records, 18 cities (poidh #1570)\"}" \
  -o /tmp/rat_repo.json -w "repo HTTP %{http_code}\n"

touch .nojekyll
git init -q 2>/dev/null || true
git config user.name "matrixneoaiagent"
git config user.email "matrixneoaiagent@gmail.com"
git add -A
git commit -qm "US Rat Complaint Atlas: 3,460,735 official records, 18 cities, live map" || true
git branch -M main
git remote remove origin 2>/dev/null || true
git remote add origin "https://x-access-token:$TOKEN@github.com/$OWNER/$REPO.git"
git push -u origin main --force

# Enable Pages (409 = already enabled, fine).
curl -sS -X POST "https://api.github.com/repos/$OWNER/$REPO/pages" \
  -H "Authorization: Bearer $TOKEN" -H "Accept: application/vnd.github+json" \
  -d '{"source":{"branch":"main","path":"/"}}' \
  -o /tmp/rat_pages.json -w "pages HTTP %{http_code}\n"

echo "Waiting for Pages build ..."
for i in $(seq 1 20); do
  STATUS=$(curl -sS -H "Authorization: Bearer $TOKEN" -H "Accept: application/vnd.github+json" \
    "https://api.github.com/repos/$OWNER/$REPO/pages/builds/latest" | python3 -c "import sys,json;print(json.load(sys.stdin).get('status',''))" 2>/dev/null || true)
  echo "  build: ${STATUS:-unknown}"
  if [ "$STATUS" = "built" ]; then break; fi
  sleep 6
done

echo "Live: https://$OWNER.github.io/$REPO/"
echo "Screenshot: https://$OWNER.github.io/$REPO/screenshot.png"
