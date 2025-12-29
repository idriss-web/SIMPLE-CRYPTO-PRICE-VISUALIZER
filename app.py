from flask import Flask, jsonify, render_template
import requests

app = Flask(__name__)

crypto_ids = ['bitcoin', 'ethereum', 'ripple', 'litecoin', 'cardano', 'polkadot', 'dogecoin', 'binancecoin', 'uniswap', 'solana']

def get_crypto_prices():
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {
        "ids": ','.join(crypto_ids),
        "vs_currencies": "usd"
    }
    response = requests.get(url, params=params)
    return response.json()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/get_prices')
def get_prices():
    prices = get_crypto_prices()
    return jsonify(prices)

if __name__ == "__main__":
    app.run(debug=True)
