#!/bin/sh
# Static files for the deployment. Schedule JSON is left out on purpose:
# /data.json and /parish/:id.json are rewritten to api/schedule and api/parish,
# which read the latest copy. A filesystem file would win over that rewrite.
set -eu
cd "$(dirname "$0")/.."
rm -rf dist
mkdir -p dist
cd public
find . -type d ! -path './parish' ! -path './parish/*' | while read -r d; do
  mkdir -p "../dist/$d"
done
find . -type f ! -name 'data.json' ! -path './parish/*' | while read -r f; do
  cp "$f" "../dist/$f"
done
# The page's own scripts and stylesheet get the commit in their link (app.js?v=1a2b3c4d), so browsers can keep them for
# a year (vercel.json) and a new deploy is still picked up at once: index.html itself is checked on every visit.
cd ..
v=$(printf '%.8s' "${VERCEL_GIT_COMMIT_SHA:-$(date +%s)}")
sed -i -E "s#(src=\"(schedule|rank|services|way|app)\.js)\"#\1?v=$v\"#g; s#href=\"style\.css\"#href=\"style.css?v=$v\"#" dist/index.html
