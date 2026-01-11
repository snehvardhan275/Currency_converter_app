from flask import Flask, jsonify, request
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

EXCHANGE_RATES = {
    "USD": 1.0, "INR": 83.12, "EUR": 0.91, "GBP": 0.79, "JPY": 147.5,
    "CAD": 1.35, "AUD": 1.52, "CHF": 0.88, "CNY": 7.23, "SGD": 1.34
}

COST_INDEX = {
    "India": {"movie_ticket": 250, "meal": 300, "bus_day": 150, "coffee": 80, "taxi_km": 25},
    "USA": {"movie_ticket": 12, "meal": 15, "bus_day": 5, "coffee": 4, "taxi_km": 2},
    "UK": {"movie_ticket": 10, "meal": 12, "bus_day": 4, "coffee": 3, "taxi_km": 1.5},
    "Japan": {"movie_ticket": 1800, "meal": 1000, "bus_day": 500, "coffee": 300, "taxi_km": 400},
    "Australia": {"movie_ticket": 18, "meal": 20, "bus_day": 8, "coffee": 5, "taxi_km": 3},
    "Canada": {"movie_ticket": 14, "meal": 16, "bus_day": 6, "coffee": 4.5, "taxi_km": 2.5}
}

RATE_HISTORY = {
    "USD_INR": [82.1, 82.5, 82.9, 83.1, 83.4, 83.2, 83.12],
    "USD_EUR": [0.92, 0.91, 0.90, 0.91, 0.92, 0.91, 0.91],
    "USD_GBP": [0.80, 0.79, 0.78, 0.79, 0.80, 0.79, 0.79],
    "USD_JPY": [145.2, 146.1, 147.5, 148.0, 147.8, 147.2, 147.5],
    "EUR_USD": [1.08, 1.09, 1.11, 1.10, 1.08, 1.10, 1.10],
    "GBP_USD": [1.25, 1.26, 1.28, 1.27, 1.25, 1.27, 1.27]
}

@app.route('/')
def home():
    return jsonify({"message": "Currency Converter API", "version": "2.0"})

@app.route('/currencies')
def get_currencies():
    return jsonify(list(EXCHANGE_RATES.keys()))

@app.route('/convert')
def convert():
    try:
        from_curr = request.args.get('from', 'USD').upper()
        to_curr = request.args.get('to', 'INR').upper()
        amount = float(request.args.get('amount', 1))
        if str(amount).lower() in ['nan', 'inf', '-inf']:
            return jsonify({"error": "Invalid amount"}), 400
        
        if from_curr not in EXCHANGE_RATES or to_curr not in EXCHANGE_RATES:
            return jsonify({"error": "Currency not supported"}), 400
        
        usd_amount = amount / EXCHANGE_RATES[from_curr]
        result = usd_amount * EXCHANGE_RATES[to_curr]
        
        return jsonify({
            'from': from_curr, 'to': to_curr, 'amount': amount,
            'result': round(result, 2), 'rate': round(EXCHANGE_RATES[to_curr] / EXCHANGE_RATES[from_curr], 4)
        })
    except (ValueError, KeyError, TypeError):
        return jsonify({"error": "Conversion failed"}), 500

@app.route('/ppp')
def calculate_ppp():
    try:
        amount = float(request.args.get('amount', 100))
        if str(amount).lower() in ['nan', 'inf', '-inf']:
            return jsonify({"error": "Invalid amount"}), 400
        country = request.args.get('country', 'India')
        
        if country not in COST_INDEX:
            return jsonify({'error': 'Country not supported'}), 400
            
        costs = COST_INDEX[country]
        return jsonify({
            'country': country, 'amount': amount,
            'purchasing_power': {
                'movie_tickets': round(amount / costs['movie_ticket'], 1),
                'restaurant_meals': round(amount / costs['meal'], 1),
                'bus_travel_days': round(amount / costs['bus_day'], 1),
                'coffee_cups': round(amount / costs['coffee'], 1),
                'taxi_km': round(amount / costs['taxi_km'], 1)
            }
        })
    except (ValueError, KeyError, TypeError):
        return jsonify({"error": "PPP calculation failed"}), 500

@app.route('/trend')
def get_trend():
    try:
        from_curr = request.args.get('from', 'USD').upper()
        to_curr = request.args.get('to', 'INR').upper()
        
        if from_curr == to_curr:
            return jsonify({'currency_pair': f"{from_curr}/{to_curr}", 'trend': 'Stable', 'change_percent': 0.0, 'signal': 'FLAT'})
        
        pair = f"{from_curr}_{to_curr}"
        if pair not in RATE_HISTORY:
            return jsonify({'error': f'Currency pair {pair} not available'}), 400
            
        rates = RATE_HISTORY[pair]
        first_rate, last_rate = rates[0], rates[-1]
        change_percent = ((last_rate - first_rate) / first_rate) * 100
        
        if change_percent > 0.1:
            trend, signal = "Strengthening", "UP"
        elif change_percent < -0.1:
            trend, signal = "Weakening", "DOWN"
        else:
            trend, signal = "Stable", "FLAT"
            
        return jsonify({
            'currency_pair': f"{from_curr}/{to_curr}", 'trend': trend,
            'change_percent': round(change_percent, 2), 'signal': signal
        })
    except (ValueError, KeyError, TypeError):
        return jsonify({'error': 'Trend analysis failed'}), 500

@app.route('/countries')
def get_countries():
    return jsonify(list(COST_INDEX.keys()))

@app.route('/health')
def health():
    return jsonify({'status': 'healthy', 'service': 'currency-converter', 'features': ['conversion', 'ppp', 'trend']})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
