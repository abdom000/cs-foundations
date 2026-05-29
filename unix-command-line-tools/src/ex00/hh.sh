#!/bin/sh
# usage: ./hh.sh "data scientist"
QUERY="${1:-data scientist}"
BASE="https://api.hh.ru/vacancies"
curl -sG --data-urlencode "text=$QUERY" --data "per_page=20" "$BASE" | jq '.' > hh.json
