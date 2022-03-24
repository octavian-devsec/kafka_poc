# kafka_python_demo

## What is it?
This is a working Proof of Concept on a Kafka messaging system using
its Python API.

## What does it do?
Through a Kafka producer-broker-consumer messaging system, metrics about website availability are
generated using the `requests` Python module, such as response code and response elapsed time. These
metrics are being used to produce messages which are then fed to a Kafka topic using a Python Kafka
producer class implementation. A Python Kafka consumer class implementation subscribes to said topic,
picks the message up and sends it to a local PostgreSQL database.

## How does it work?
The system is launching 5 Docker containers:
- the Zookeeper container, which is, a requirement for Kafka to work;
- the Kafka container, where the broker and the topics reside;
- the Kafka producer container, where messages are being produced and sent to the topic;
- the Kafka consumer container, where messages are being consumed from the Kafka topic;
- the Postgres container, which contains a database where consumed messages are being stored;

## What prerequisites do I need to have installed on my machine?
- docker and docker-compose should be already installed. Else, if running Debian-based Linux (Ubuntu):
```bash
sudo apt install docker
sudo apt install docker-compose
```

## How can I install this project and see it in action?
```bash
git clone https://github.com/aiven-recruitment/python-20220322-deck451.git
./scripts/start.sh
```

or you could download the .tar.gz archive file and then
```bash
tar -xzf python-20220322-deck451.tar.gz
```

## How do I check that the system is actually doing what it's supposed to?
```bash
docker exec -it postgres_container psql -U postgres_user -d postgres_db
```
Once you're in the database, simply do
```bash
select * from metrics;
```
To exit the database:
```bash
\q
```
To exit the postgres container:
```bash
exit
```

## How do I stop the whole system?
```bash
./scripts/stop.sh
```

