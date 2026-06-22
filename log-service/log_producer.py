from kafka import KafkaProducer
import json
import time

producer = None

while producer is None:

    try:

        producer = KafkaProducer(
            bootstrap_servers='kafka:9092',
            value_serializer=lambda v: json.dumps(v).encode('utf-8')
        )

        print("Connected to Kafka")

    except Exception as e:

        print("Waiting for Kafka...", e)

        time.sleep(5)

def send_log(data):

    producer.send("logs", data)

    producer.flush()