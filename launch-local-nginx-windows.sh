#!/bin/bash

docker rm -f currency-exchange-frontend-nginx
docker container run -d --name currency-exchange-frontend-nginx --add-host=host.docker.internal:host-gateway -p 8888:80 \
  -v $(pwd -W)/src/frontend/currency-exchange-frontend-main:/usr/share/nginx/html \
  -v $(pwd -W)/nginx/nginx.conf:/etc/nginx/conf.d/default.conf \
  nginx

