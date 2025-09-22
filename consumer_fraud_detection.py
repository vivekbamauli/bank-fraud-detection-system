# consumer_fraud_detection.py
from kafka import KafkaConsumer, KafkaProducer
import json, joblib

model = joblib.load("fraud_model.pkl")

consumer = KafkaConsumer("transactions_topic",
                         bootstrap_servers="localhost:9092",
                         value_deserializer=lambda m: json.loads(m.decode("utf-8")))

producer = KafkaProducer(bootstrap_servers="localhost:9092",
                         value_serializer=lambda v: json.dumps(v).encode("utf-8"))

for msg in consumer:
    transaction = msg.value
    
    features = [[transaction["amount"], transaction["time"], 
                 transaction["location_id"], transaction["device_id"]]]
    
    prediction = model.predict(features)[0]
    
    if prediction == 1:
        alert = {
            "transaction_id": transaction["transaction_id"],
            "user_id": transaction["user_id"],
            "amount": transaction["amount"],
            "status": "FRAUD ALERT"
        }
        producer.send("fraud_alerts_topic", value=alert)
        print(" Fraud Detected:", alert)
    else:
        print(" Normal:", transaction)
