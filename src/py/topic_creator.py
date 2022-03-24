"""Kafka topic creator module."""

from kafka.admin import KafkaAdminClient, NewTopic

class DemoTopicCreator():
    """Kafka topic creator class."""
    def __init__(self, kafka):
        """Kafka topic creator class initializer."""
        self.kafka = kafka
        self.admin_client = KafkaAdminClient(bootstrap_servers=self.kafka)

    def create_topic(self, topic):
        """Create topic method."""
        topic_list = []
        topic_list.append(NewTopic(name=topic, num_partitions=1, replication_factor=1))
        self.admin_client.create_topics(new_topics=topic_list, validate_only=False)

    def close(self):
        """Close method."""
        self.admin_client.close()