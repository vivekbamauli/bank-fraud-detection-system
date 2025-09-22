# producer_transactions.py
import random
from kafka import KafkaProducer
import json
import time

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

while True:
    # Random amount
    if random.random() < 0.4:  # 40% chance → fraud
        amount = random.uniform(4000, 5000)  # high amounts → likely fraud
    else:
        amount = random.uniform(10, 3000)

    transaction = {
        "transaction_id": random.randint(1000, 9999),
        "user_id": random.randint(1, 50),
        "amount": round(amount, 2),
        "location_id": random.randint(1, 10),
        "device_id": random.randint(100, 200),
        "time": random.randint(0, 24)
    }

    producer.send("transactions_topic", value=transaction)
    print(" Sent Transaction:", transaction)
    time.sleep(1)
