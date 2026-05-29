#!/usr/bin/env bash
set -euo pipefail

START_DATE="2026-01-16"
END_DATE=$(date +%Y-%m-%d)

current="$START_DATE"
while [[ "$current" < "$END_DATE" || "$current" == "$END_DATE" ]]; do
    echo "Generating newsletter for $current..."
    python src/main.py --as-of "$current"
    current=$(date -j -v+1d -f "%Y-%m-%d" "$current" +%Y-%m-%d)
done

echo "Done. All newsletters generated from $START_DATE to $END_DATE."
