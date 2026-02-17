from flask import Flask, request, jsonify, send_from_directory
from prometheus_flask_exporter import PrometheusMetrics
import os
import uuid
from datetime import datetime
import logging
from pythonjsonlogger import jsonlogger

# Initialize Flask app
app = Flask(__name__, static_folder='../frontend', static_url_path='')

# Metrics
metrics = PrometheusMetrics(app)

# Setup logging
logger = logging.getLogger()
handler = logging.StreamHandler()
formatter = jsonlogger.JsonFormatter('%(asctime)s %(levelname)s %(name)s %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)
logger.setLevel(logging.INFO)

# --- API Stubs for Lyrical Features ---

@app.route('/api/v1/trends', methods=['GET'])
def get_trends():
    """Mock integration with Google Trends for Kenyan Music."""
    return jsonify({
        "location": "Kenya",
        "trending_artists": ["Nyaduse", "Toxic Lyrikali", "Tyla", "Rema"],
        "rising_queries": ["Backbencher lyrics", "Donjo Maber remix", "Pawa dance challenge"],
        "timestamp": datetime.utcnow().isoformat()
    })

@app.route('/api/v1/karaoke/generate', methods=['POST'])
def generate_karaoke():
    """Stub for AI Karaoke Video Generator (PyTorch backend)."""
    data = request.get_json()
    track_id = data.get('track_id')
    logger.info(f"Generating Karaoke for track: {track_id}")
    
    return jsonify({
        "status": "processing",
        "job_id": str(uuid.uuid4()),
        "estimated_time": "120s",
        "message": "AI is removing vocals and syncing lyrics..."
    }), 202

@app.route('/api/v1/remix/royalties', methods=['GET'])
def get_royalties():
    """Stub for Avalanche Blockchain-lite micro-royalties."""
    user_id = request.args.get('user_id', 'default_user')
    return jsonify({
        "user_id": user_id,
        "pending_balance_ksh": 145.50,
        "total_earned_ksh": 12500.00,
        "network": "Avalanche C-Chain",
        "last_payout": "2026-02-05T12:00:00Z"
    })

@app.route('/api/v1/payments/mpesa', methods=['POST'])
def trigger_mpesa():
    """Stub for M-Pesa Daraja API integration."""
    data = request.get_json()
    phone = data.get('phone')
    amount = data.get('amount')
    
    logger.info(f"Triggering STK Push: {amount} to {phone}")
    return jsonify({
        "MerchantRequestID": str(uuid.uuid4()),
        "ResponseCode": "0",
        "CustomerMessage": "Success. Please enter your M-Pesa PIN on your phone."
    })

# --- Static Routes ---

@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/styles.css')
def serve_css():
    return send_from_directory(app.static_folder, 'styles.css')

@app.route('/app.js')
def serve_js():
    return send_from_directory(app.static_folder, 'app.js')

@app.route('/health')
def health():
    return jsonify({
        "status": "UP",
        "service": "lyrikali-mix",
        "version": "2.0.0-beta"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
