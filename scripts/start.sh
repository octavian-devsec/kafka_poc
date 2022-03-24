#!/bin/sh

# turn the containers off and remove them
docker-compose --env-file ./docker/.env -f ./docker/docker-compose.yaml down

# build image for kafka producer
docker build -f ./docker/dockerfile-producer -t producer:latest .
if [ $? -ne 0 ]
then
    echo "Error building producer image"
    exit 1
fi

# build image for kafka consumer
docker build -f ./docker/dockerfile-consumer -t consumer:latest .
if [ $? -ne 0 ]
then
    echo "Error building consumer image"
    exit 1
fi

# create the network of containers
docker-compose --env-file ./docker/.env -f ./docker/docker-compose.yaml up -d

exit 0
