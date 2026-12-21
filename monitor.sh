#!/bin/bash

mkdir -p measurements

while true; do
    ./nettest -c nettfart-ms1a.measurementservers.net -json \
        > "measurements/$(date +'%Y-%m-%d %H-%M-%S').json"

    sleep 600
done
