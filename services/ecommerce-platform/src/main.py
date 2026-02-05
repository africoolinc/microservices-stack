from flask import Flask, jsonify
from prometheus_flask_exporter import PrometheusMetrics
import os

app = Flask(__name__)
metrics = PrometheusMetrics(app)

@app.route('/')
def home():
    return "<h1>E-Commerce Service</h1><p>Status: Online</p>"

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "service": "ecommerce"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
