from flask import Flask, request, jsonify

app = Flask(__name__)

EXPECTED_SECRET = "your_secret_here"  # same as you’ll submit in Google Form

@app.route("/api-endpoint", methods=["POST"])
def api_endpoint():
    data = request.get_json(force=True)
    if data.get("secret") != EXPECTED_SECRET:
        return jsonify({"error": "invalid secret"}), 403
    print("✅ Received request:", data)
    return jsonify({"status": "ok", "task": data.get("task")}), 200

if __name__ == "__main__":
    app.run(port=8080)
