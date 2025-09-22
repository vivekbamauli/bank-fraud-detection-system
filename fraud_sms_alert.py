# fraud_sms_alert.py
from kafka import KafkaConsumer
from twilio.rest import Client
import json

# Twilio setup
account_sid = "AC631f5bb09a73dd8b15143f5382c58d44"
auth_token = "3de390117d0e873cbb8ec0b78f6020cf"
twilio_number = "+12513519141"
user_number = "+919719590617"

client = Client(account_sid, auth_token)

consumer = KafkaConsumer("fraud_alerts_topic",
                         bootstrap_servers="localhost:9092",
                         value_deserializer=lambda m: json.loads(m.decode("utf-8")))

for msg in consumer:
    alert = msg.value
    sms_body = f" Fraud Alert!\nUser: {alert['user_id']}\nAmount: {alert['amount']}\nTxn ID: {alert['transaction_id']}"

    message = client.messages.create(
        body=sms_body,
        from_=twilio_number,
        to=user_number
    )
    print(f" SMS sent: {sms_body}")
