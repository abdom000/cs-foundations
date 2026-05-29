#!/bin/sh
set -e
DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
DATA="$DIR/pies_bars.dat"
PY="$DIR/ellswose/bin/python"

"$PY" -m termgraph.termgraph "$DATA" \
  --delim ',' \
  --color green magenta \
  --width 60 \
  --format "{:,.2f}" \
  --title "Pies vs Bars (2007–2011)"
