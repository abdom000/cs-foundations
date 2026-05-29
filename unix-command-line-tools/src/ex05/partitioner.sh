#!/bin/sh
SRC="../ex03/hh_positions.csv"
HEADER=$(head -n 1 "$SRC")
dates=$(tail -n +2 "$SRC" | awk -F',' '{df=$2;gsub(/^"|"$/,"",df); split(df,a,"T"); print a[1]}' | sort -u)
for d in $dates; do
  printf '%s\n' "$HEADER" > "$d.csv"
done
tail -n +2 "$SRC" | awk -F',' '{df=$2;gsub(/^"|"$/,"",df); split(df,a,"T"); print >> (a[1] ".csv")}'
