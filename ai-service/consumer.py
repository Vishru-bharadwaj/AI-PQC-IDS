from kafka import KafkaConsumer
import json
import numpy as np
import requests
import time

from model import load_lstm_model
from autoencoder import load_autoencoder

# ---------------- LOAD MODELS ----------------

lstm_model = load_lstm_model()

autoencoder = load_autoencoder()

THRESHOLD = 0.1

# ---------------- WAIT FOR KAFKA ----------------

consumer = None

while consumer is None:

    try:

        consumer = KafkaConsumer(
            'logs',
            bootstrap_servers='kafka:9092',
            value_deserializer=lambda x: json.loads(x.decode('utf-8')),
            auto_offset_reset='latest'
        )

        print("✅ Connected to Kafka")

    except Exception as e:

        print("⏳ Waiting for Kafka...", e)

        time.sleep(5)

# ---------------- PROCESS STREAM ----------------

for msg in consumer:

    try:

        log = msg.value

        print("\n📥 Received Log:", log)

        requests_count = log.get("requests", 0)

        bytes_count = log.get("bytes", 0)

        # ---------------- AI PREDICTION ----------------

        features = np.array(
            [requests_count, bytes_count]
        ).reshape(1,1,2)

        prediction = lstm_model.predict(features)

        prediction_value = float(prediction[0][0])

        print("🧠 Prediction:", prediction_value)

        # ---------------- AUTOENCODER ----------------

        flat_features = np.array(
            [requests_count, bytes_count]
        ).reshape(1,2)

        reconstructed = autoencoder.predict(flat_features)

        error = np.mean(
            (flat_features - reconstructed) ** 2
        )

        print("⚠️ Reconstruction Error:", error)

        # ---------------- ATTACK DETECTION ----------------

        attack_detected = False

        # AI prediction
        if prediction_value > 0.5:

            attack_detected = True

        # anomaly detection
        elif error > THRESHOLD:

            attack_detected = True

        # high request flood
        elif requests_count > 1000:

            attack_detected = True

        # ---------------- RESPONSE ----------------

        if attack_detected:

            print("🚨 ATTACK DETECTED")

            response = requests.post(
                "http://response-service:5003/block",
                json={
                    "ip": "192.168.1.100"
                }
            )

            print("🛡️ Response:", response.text)

        else:

            print("✅ Normal Traffic")

    except Exception as e:

        print("❌ Processing Error:", e)