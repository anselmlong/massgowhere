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
# The page's own scripts and stylesheets get a hash of their contents in their link (app.js?v=1a2b3c4d), so a deploy that
# only brings new Mass times doesn't make browsers download them again, and a changed file is picked up at once:
# index.html itself is checked on every visit. They are kept a day, not for good (vercel.json): the server ignores ?v=,
# so a link opened mid-deploy can fetch the old file, and that must not outlive the day.
cd ..
for f in $(grep -oE '(src|href)="[^":/][^":]*\.(js|css)"' dist/index.html | cut -d'"' -f2); do
  hash=$(git hash-object "dist/$f")
  sed -i "s#\"$f\"#\"$f?v=$(printf '%.8s' "$hash")\"#" dist/index.html
done
