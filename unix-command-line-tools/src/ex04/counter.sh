#!/bin/sh
( echo '"name","count"' \
; tail -n +2 ../ex03/hh_positions.csv \
| awk -F',' '{gsub(/^"|"$/,"",$3); print $3}' \
| sort \
| uniq -c \
| sort -nr \
| awk '{printf "\"%s\",%d\n",$2,$1}' ) > hh_uniq_positions.csv
