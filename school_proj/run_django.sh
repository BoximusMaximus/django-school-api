#!/bin/bash

docker build -t django-img .

docker run \
  --rm \
  --name django-container \
  --network school-network \
  -p 8000:8000 \
  -v $(pwd):$(pwd) -w $(pwd) \
  -d \
  django-img