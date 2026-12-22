#!/bin/sh
# Vercel Ignored Build Step. Exit 0 skips the build; exit 1 builds.
# The site serves the copy of public/data.json and public/parish bundled at build time (lib/live-data.js), so a data
# refresh must build or visitors never see it: skipping them froze the live times from 30 Nov to 22 Dec 2026.
# Only a commit that touches nothing but data/ (the pipeline's own files, not deployed) is skipped.
set -eu
if ! git rev-parse --verify HEAD^ >/dev/null 2>&1; then
  echo "no parent commit; building"
  exit 1
fi
if git diff --quiet HEAD^ HEAD -- ':!data'; then
  echo "only data/ changed; skipping the Vercel build"
  exit 0
fi
echo "site or schedule changed; building"
exit 1
