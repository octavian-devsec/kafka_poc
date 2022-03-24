"""Kafka consumer module."""

from os import environ
import json
from kafka import KafkaConsumer, errors
import psycopg2


class DemoConsumer():
    """Kafka consumer class."""
    def __init__(self, kafka, topic, db_creds, db_coords):
        """Kafka consumer class initializer."""
        self.kafka = kafka
        self.topic = topic
        self.db_creds = db_creds
        self.db_coords = db_coords
        self.consumer = KafkaConsumer(
            self.topic,
            bootstrap_servers=self.kafka,
            auto_offset_reset="earliest",
            value_deserializer=lambda v: json.loads(v.decode('utf-8')))

    def write_to_db(self, data):
        """Write record to db."""
        try:
            connection = psycopg2.connect(
                user=self.db_creds.split(":")[0],
                password=self.db_creds.split(":")[1],
                database=self.db_coords.split(":")[0],
                host=self.db_coords.split(":")[1],
                port=self.db_coords.split(":")[2])
            cursor = connection.cursor()
            query = """INSERT INTO metrics (url, elapsed, code) VALUES (%s,%s,%s)"""
            record = (data["url"], data["elapsed"], data["code"])
            cursor.execute(query, record)
            connection.commit()
        except psycopg2.Error as error:
            raise psycopg2.Error from error
        finally:
            if connection:
                cursor.close()
                connection.close()

    def close(self):
        """Close the consumer."""
        if self.consumer:
            self.consumer.close()


if __name__ == "__main__":
    DB_CREDS = environ.get("PG_USER") + ":" + environ.get("PG_PWD")
    DB_COORDS = environ.get("PG_DB") + ":" + environ.get("PG_HOST") + ":" + environ.get("PG_PORT")
    KAFKA = environ.get("KAFKA")
    TOPIC = environ.get("TOPIC")

    try:
        cns: DemoConsumer = None
        cns = DemoConsumer(KAFKA, TOPIC, DB_CREDS, DB_COORDS)
        for message in cns.consumer:
            cns.write_to_db(message.value)
    except psycopg2.Error as error:
        print("Failed to insert record into metrics table: ", error)
    except errors.KafkaError as error:
        print("Kafka exception encountered - WIP", error)
    finally:
        if cns:
            cns.close()
