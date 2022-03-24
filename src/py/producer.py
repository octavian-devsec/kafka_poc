"""Kafka producer module."""

from os import environ
import time
import json
import random
import requests
from kafka import KafkaProducer, errors
from topic_creator import DemoTopicCreator


class DemoProducer():
    """Kafka producer class."""
    def __init__(self, kafka, url, topic):
        """Kafka producer class initializer."""
        self.topic = topic
        self.kafka = kafka
        self.url = url
        self.producer = KafkaProducer(
            bootstrap_servers=self.kafka,
            value_serializer=lambda v: json.dumps(v).encode('utf-8'),
            retries=5,
            acks="all"
        )

    def generate_message(self):
        """Generate website metrics."""
        response = requests.get(self.url)
        return {
            "url": self.url,
            "elapsed": response.elapsed.total_seconds(),
            "code": response.status_code
        }

    def publish_to_topic(self, message):
        """Publish message to topic."""
        return self.producer.send(topic=self.topic, value=message)

    def close(self):
        """Close producer."""
        if self.producer:
            self.producer.close()


if __name__ == "__main__":
    URL = environ.get("URL")
    KAFKA = environ.get("KAFKA")
    TOPIC = environ.get("TOPIC")

    try:
        topic_creator = DemoTopicCreator(KAFKA)
        topic_creator.create_topic(TOPIC)
        prd: DemoProducer = None
        prd = DemoProducer(KAFKA, URL, TOPIC)
        while True:
            msg = prd.generate_message()
            ack = prd.publish_to_topic(msg)
            time.sleep(random.randint(1, 5))
    except requests.exceptions.ConnectionError as error:
        print("Can't connect to specified url:", error)
    except errors.KafkaTimeoutError as error:
        print("Kafka timeout error occurred", error)
    except errors.KafkaError as error:
        print("Kafka exception encountered - WIP", error)
    finally:
        if prd:
            prd.close()
