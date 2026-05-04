from fastapi import FastAPI
from app.producers.event_producer import EventProducer

app = FastAPI()
producer = EventProducer()

@app.post("/signup")
def signup(user: dict):
    producer.send_event("notifications", {
        "type": "signup",
        "user": user
    })
    return {"status": "queued"}