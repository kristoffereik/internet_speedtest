#!/bin/bash

cd "$(dirname "$0")" || exit 1

mkdir -p measurements

while true; do
    filename="measurements/$(date +'%Y-%m-%d %H-%M-%S').json"

    if ./nettest -c nettfart-ms1a.measurementservers.net -json > "${filename}.tmp"; then
        mv "${filename}.tmp" "$filename"

        uv run merge_data_and_present.py
    else
        rm -f "${filename}.tmp"
        echo "Measurement failed: $(date)" >&2
    fi

    sleep 600
done