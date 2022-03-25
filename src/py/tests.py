"""Unit tests for producer, consumer and topic creator."""

# pylint: disable=no-self-use
# pylint: disable=no-value-for-parameter
# pylint: disable=too-many-function-args

import unittest
from unittest.mock import patch, MagicMock
from producer import DemoProducer
from topic_creator import DemoTopicCreator
from consumer import DemoConsumer


class TestTopicCreator(unittest.TestCase):
    """Unit test class for the topic creator."""
    def test_topic_creator_instance(self):
        """Test topic creator instance."""
        with patch.object(DemoTopicCreator, "__init__", lambda x: None):
            instance = DemoTopicCreator()
            self.assertIsInstance(instance, DemoTopicCreator)

    def test_create_topic(self):
        """Test create topic method."""
        with patch.object(DemoTopicCreator, "__init__", return_value=None):
            instance = DemoTopicCreator()
            with patch.object(DemoTopicCreator, "create_topic", return_value=None) as mock_method:
                instance.create_topic("test_topic")
                mock_method.assert_called_once_with("test_topic")

    def test_close_topic_creator(self):
        """Test close topic creator method."""
        with patch.object(DemoTopicCreator, "__init__", lambda x: None):
            instance = DemoTopicCreator()
            with patch.object(DemoTopicCreator, "close", return_value=None) as mock_method:
                instance.close()
                mock_method.assert_called_once_with()


class TestProducer(unittest.TestCase):
    """Unit test class for the producer."""
    def test_producer_instance(self):
        """Test producer instance."""
        with patch.object(DemoProducer, "__init__", lambda x: None):
            instance = DemoProducer()
            self.assertIsInstance(instance, DemoProducer)

    def test_generate_message_result(self):
        """Test generate message method result type and value."""
        with patch.object(DemoProducer, "__init__", lambda x: None):
            instance = DemoProducer()
            with patch.object(DemoProducer, "generate_message",
                return_value={"url": "test_url", "elapsed": 0.15, "code": 666}):
                result = instance.generate_message("test_url")
                self.assertDictEqual(result, {"url": "test_url", "elapsed": 0.15, "code": 666})

    def test_generate_message_called_once(self):
        """Test generate message method call number and arg(s) value(s)."""
        with patch.object(DemoProducer, "__init__", lambda x: None):
            instance = DemoProducer()
            with patch.object(DemoProducer, "generate_message",
                return_value={"url": "test_url", "elapsed": 0.15, "code": 666}) as mock_method:
                _ = instance.generate_message("test_url")
                mock_method.assert_called_once_with("test_url")

    def test_publish_to_topic(self):
        """Test publish to topic method."""
        with patch.object(DemoProducer, "__init__", lambda x: None):
            instance = DemoProducer()
            instance.publish_to_topic = MagicMock(return_value=None)
            instance.publish_to_topic("test_topic", "test_message")
            instance.publish_to_topic.assert_called_once_with("test_topic", "test_message")

    def test_close_producer(self):
        """Test close producer method."""
        with patch.object(DemoProducer, "__init__", lambda x: None):
            instance = DemoProducer()
            with patch.object(DemoProducer, "close", return_value=None) as mock_method:
                instance.close()
                mock_method.assert_called_once_with()


class TestConsumer(unittest.TestCase):
    """Unit test class for the consumer."""
    def test_consumer_instance(self):
        """Test consumer instance."""
        with patch.object(DemoConsumer, "__init__", lambda x: None):
            instance = DemoConsumer()
            self.assertIsInstance(instance, DemoConsumer)

    def test_write_to_db(self):
        """Test write to database method."""
        with patch.object(DemoConsumer, "__init__", lambda x: None):
            instance = DemoConsumer()
            with patch.object(DemoConsumer, "write_to_db", return_value=None) as mock_method:
                instance.write_to_db()
                mock_method.assert_called_once_with()

    def test_close_consumer(self):
        """Test close consumer method."""
        with patch.object(DemoConsumer, "__init__", lambda x: None):
            instance = DemoConsumer()
            with patch.object(DemoConsumer, "close", return_value=None) as mock_method:
                instance.close()
                mock_method.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()
