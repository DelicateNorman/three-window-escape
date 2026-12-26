#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
for file in local axis independent finite;do python3 -B "$file.py";done
