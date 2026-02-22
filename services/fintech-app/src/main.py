from flask import Flask, request, jsonify, send_from_directory, render_template
from prometheus_flask_exporter import PrometheusMetrics
import os
import json
import uuid
from datetime import datetime

app = Flask(__name__, 
    static_folder='../frontend', 
    static_url_path='',
    template_folder='../templates')

metrics = PrometheusMetrics(app)

# Mock Data
wallets = {
    "usdc_primary": {"id": "usdc_primary", "name": "Primary USDC", "balance": 11.97, "currency": "USD"},
    "btc_cold": {"id": "btc_cold", "name": "Bitcoin Cold Storage", "balance": 1.84, "currency": "BTC"},
    "mpesa_pool": {"id": "mpesa_pool", "name": "M-Pesa Pool", "balance": 450000, "currency": "KES"}
}

transactions = []

# Routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/health')
def health():
    return jsonify({"service": "fintech", "status": "healthy"})

@app.route('/api/wallets')
def get_wallets():
    return jsonify({"wallets": list(wallets.values())})

@app.route('/api/wallets/<wallet_id>')
def get_wallet(wallet_id):
    wallet = wallets.get(wallet_id)
    if wallet:
        return jsonify(wallet)
    return jsonify({"error": "Wallet not found"}), 404

@app.route('/api/transactions', methods=['GET', 'POST'])
def handle_transactions():
    if request.method == 'POST':
        data = request.get_json()
        tx = {
            "id": str(uuid.uuid4()),
            "type": data.get('type', 'transfer'),
            "amount": data.get('amount'),
            "currency": data.get('currency', 'USD'),
            "from": data.get('from'),
            "to": data.get('to'),
            "status": "completed",
            "timestamp": datetime.now().isoformat()
        }
        transactions.append(tx)
        return jsonify({"success": True, "transaction": tx})
    return jsonify({"transactions": transactions[-50:]})

@app.route('/api/pricing')
def get_pricing():
    return jsonify({
        "plans": [
            {"id": "starter", "name": "Starter", "price": 100, "currency": "USD", "features": ["Basic wallet", "Mobile money", "Standard fees", "Community access", "Email support"]},
            {"id": "pro", "name": "Pro", "price": 200, "currency": "USD", "features": ["Everything in Starter", "Priority processing", "Advanced DeFi", "DAO voting", "API access"]},
            {"id": "advanced", "name": "Advanced", "price": 300, "currency": "USD", "features": ["Everything in Pro", "White-label", "Custom integrations", "Dedicated manager", "Enterprise SLA"]}
        ]
    })

@app.route('/api/stats')
def get_stats():
    return jsonify({
        "marketSize": "T+",
        "targetUsers": "1M+",
        "verticals": 5,
        "tvl": "00B",
        "daoAssets": "0B",
        "aiBlockchain": "B",
        "gaming": "0B"
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
