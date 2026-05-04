from kafka import KafkaProducer
import os

class KafkaClient:
    def __init__(self):
        self.producer = KafkaProducer(
            bootstrap_servers=os.environ.get("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092"),
            value_serializer=lambda v: v.encode("utf-8")
        )

    def send(self, topic, message):
        self.producer.send(topic, message)