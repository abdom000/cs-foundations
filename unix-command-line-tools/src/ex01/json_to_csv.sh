#!/bin/sh
# usage: ./json_to_csv.sh
jq -r -f filter.jq ../ex00/hh.json > hh.csv
