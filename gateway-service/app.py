from flask import Flask, request, jsonify
from shared.pqc.kyber import generate_keypair, decapsulate
import requests
import sys
import os

sys.path.append(os.path.abspath("./"))

app = Flask(__name__)

kem, public_key = generate_keypair()

@app.route("/key", methods=["GET"])
def get_key():
    return jsonify({"public_key": public_key.hex()})

@app.route("/secure-data", methods=["POST"])
def secure_data():
    ciphertext = bytes.fromhex(request.json["ciphertext"])
    encrypted_payload = request.json["data"]

    shared_secret = decapsulate(kem, ciphertext)

    # Forward to log service
    requests.post("http://log-service:5001/log", json={
        "data": encrypted_payload
    })

    return jsonify({"status": "processed"})