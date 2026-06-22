from flask import Flask, request, jsonify
from kafka import KafkaProducer

import json
import time

app = Flask(__name__)

# ---------------- KAFKA PRODUCER ----------------

producer = KafkaProducer(

    bootstrap_servers='kafka:9092',

    value_serializer=lambda v:
        json.dumps(v).encode('utf-8')
)

# ---------------- ROOT ----------------

@app.route("/")

def home():

    return "Log Service Running"

# ---------------- LOG ENDPOINT ----------------

@app.route("/log", methods=["POST"])

def receive_log():

    try:

        # Incoming JSON data
        data = request.json

        # ---------------- REAL CLIENT IP ----------------

        client_ip = request.remote_addr

        # Add metadata
        data["client_ip"] = client_ip

        data["timestamp"] = time.strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        # ---------------- SEND TO KAFKA ----------------

        producer.send("logs", data)

        producer.flush()

        print("\n📥 LOG RECEIVED")
        print("🌐 Client IP:", client_ip)
        print("📦 Data:", data)

        return jsonify({

            "status": "success",

            "client_ip": client_ip,

            "data": data

        })

    except Exception as e:

        print("❌ Error:", e)

        return jsonify({

            "status": "error",

            "message": str(e)

        }), 500

# ---------------- START APP ----------------

print("🚀 Log Service Running on Port 5001")

app.run(
    host="0.0.0.0",
    port=5001,
    debug=False
)