from kafka import KafkaConsumer
import json
import os

consumer = KafkaConsumer(
    "notifications",
    bootstrap_servers=os.environ.get("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092"),
    value_deserializer=lambda x: json.loads(x.decode("utf-8"))
)

for msg in consumer:
    event = msg.value

    if event["type"] == "signup":
        print("send email to", event["user"])