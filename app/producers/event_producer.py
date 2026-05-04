from app.core.kafka_client import KafkaClient
import json

class EventProducer:
    def __init__(self):
        self.kafka = KafkaClient()

    def send_event(self, topic, event: dict):
        self.kafka.send(topic, json.dumps(event))