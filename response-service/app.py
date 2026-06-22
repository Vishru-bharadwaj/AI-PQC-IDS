from flask import Flask, request, jsonify

app = Flask(__name__)

# ---------------- GLOBAL STORAGE ----------------

security_events = []

# ---------------- BLOCK ENDPOINT ----------------

@app.route("/block", methods=["POST"])

def block_ip():

    data = request.json

    ip = data.get("ip", "Unknown")

    event = {
        "ip": ip,
        "action": "BLOCKED",
        "status": "Threat Isolated"
    }

    security_events.append(event)

    print("🚨 BLOCK EVENT ADDED:", event)

    return jsonify({
        "message": "IP Blocked Successfully",
        "event": event
    })

# ---------------- EVENTS ENDPOINT ----------------

@app.route("/events", methods=["GET"])

def get_events():

    print("📡 Sending Events:", security_events)

    return jsonify({
        "events": security_events
    })

# ---------------- ROOT ----------------

@app.route("/")

def home():

    return "Response Service Running"

# ---------------- START ----------------

print("🛡️ Response Service Running on Port 5003")

app.run(
    host="0.0.0.0",
    port=5003,
    debug=False
)