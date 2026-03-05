from flask import Flask, jsonify
import socket
import os

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Huawei Cloud CCE Demo Application",
        "hostname": socket.gethostname(),
        "environment": os.getenv("ENVIRONMENT", "PoC"),
        "status": "running"
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"})

@app.route("/info")
def info():
    return jsonify({
        "app": "CCE PoC Demo",
        "version": "1.0",
        "platform": "Huawei Cloud CCE"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)