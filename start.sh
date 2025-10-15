#!/bin/bash

set -euo pipefail

docker build -t restub .

if [[ -n ${NETWORK:-} ]]; then
    docker run -it --rm \
        --network ${NETWORK} \
        --name restub \
        restub
else
    docker run -it --rm \
        --port 8080:8080 \
        --name restub \
        restub
fi
