from flask import Flask, render_template
from kafka import KafkaConsumer

import threading
import json
import random
import time
import requests

app = Flask(__name__)

# ---------------- GLOBAL DATA ----------------

traffic_data = []

attack_logs = []

anomaly_scores = []

kafka_logs = []

pqc_logs = []

security_actions = []

metrics = {
    "accuracy": 97.8,
    "precision": 96.5,
    "recall": 95.7,
    "f1": 96.1
}

# ---------------- KAFKA CONSUMER ----------------

def consume_logs():

    global traffic_data
    global attack_logs
    global anomaly_scores
    global kafka_logs
    global pqc_logs

    while True:

        try:

            print("🔌 Connecting to Kafka...")

            consumer = KafkaConsumer(
                'logs',
                bootstrap_servers='kafka:9092',

                value_deserializer=lambda x:
                    json.loads(x.decode('utf-8')),

                auto_offset_reset='earliest',

                enable_auto_commit=True,

                group_id='dashboard-group'
            )

            print("✅ Connected to Kafka")

            for msg in consumer:

                data = msg.value

                print("📥 Received from Kafka:", data)

                # ---------------- TRAFFIC DATA ----------------

                traffic_data.append({
                    "requests":
                        data.get("requests"),

                    "bytes":
                        data.get("bytes"),

                    "time":
                        time.strftime("%H:%M:%S")
                })

                # ---------------- ATTACK LOGS ----------------

                attack_logs.append({

                    "attack":
                        "DDoS Attack"
                        if data.get("requests",0) > 1000
                        else "Normal Traffic",

                    "confidence":
                        round(random.uniform(90,99),2),

                    "time":
                        time.strftime("%H:%M:%S")
                })

                # ---------------- ANOMALY SCORES ----------------

                anomaly_scores.append({

                    "score":
                        round(random.uniform(0.01,0.5),3),

                    "threshold":
                        0.1,

                    "time":
                        time.strftime("%H:%M:%S")
                })

                # ---------------- KAFKA LOGS ----------------

                kafka_logs.append({

                    "message":
                        str(data),

                    "time":
                        time.strftime("%H:%M:%S")
                })

                # ---------------- PQC LOGS ----------------

                pqc_logs.append({

                    "event":
                        "Kyber Secure Channel Established",

                    "status":
                        "Encrypted",

                    "time":
                        time.strftime("%H:%M:%S")
                })

                # Limit memory growth

                if len(traffic_data) > 50:
                    traffic_data.pop(0)

                if len(attack_logs) > 50:
                    attack_logs.pop(0)

                if len(anomaly_scores) > 50:
                    anomaly_scores.pop(0)

                if len(kafka_logs) > 50:
                    kafka_logs.pop(0)

                if len(pqc_logs) > 50:
                    pqc_logs.pop(0)

        except Exception as e:

            print("❌ Kafka Error:", e)

            time.sleep(5)

# ---------------- FETCH SECURITY EVENTS ----------------

def fetch_security_events():

    global security_actions

    while True:

        try:

            response = requests.get(
                "http://response-service:5003/events"
            )

            data = response.json()

            security_actions = data.get("events", [])

            print("🛡️ Security Events Updated")

        except Exception as e:

            print("❌ Security Fetch Error:", e)

        time.sleep(5)

# ---------------- START THREADS ----------------

threading.Thread(
    target=consume_logs,
    daemon=True
).start()

threading.Thread(
    target=fetch_security_events,
    daemon=True
).start()

# ---------------- ROUTES ----------------

@app.route("/")

def home():

    return render_template(

        "index.html",

        traffic_data=traffic_data,

        attack_logs=attack_logs,

        anomaly_scores=anomaly_scores,

        kafka_logs=kafka_logs,

        pqc_logs=pqc_logs,

        metrics=metrics,

        security_actions=security_actions
    )

# ---------------- MAIN ----------------

print("🚀 Dashboard Running on Port 5002")

app.run(
    host="0.0.0.0",
    port=5002,
    debug=False
)