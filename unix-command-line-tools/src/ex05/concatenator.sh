#!/bin/sh
first=1
for f in $(printf "%s\n" 20*.csv | LC_ALL=C sort); do
  if [ "$first" -eq 1 ]; then
    head -n 1 "$f"
    first=0
  fi
  tail -n +2 "$f"
done
