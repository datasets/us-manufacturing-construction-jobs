#!/bin/sh
# Download the BLS series from FRED (St. Louis Fed) into archive/.
set -e
cd "$(dirname "$0")/.."
for id in PAYEMS MANEMP USCONS CES2023610001 CES2023800101 LNS12300060; do
  curl -sfL "https://fred.stlouisfed.org/graph/fredgraph.csv?id=$id" -o "archive/$id.csv"
done
