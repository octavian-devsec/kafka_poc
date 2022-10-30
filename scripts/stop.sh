#!/bin/sh

# turn the containers off and remove them
docker-compose --env-file ./docker/.env -f ./docker/docker-compose.yaml down