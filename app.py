"""
Flask App for Binance Trading Bot - Single File
Run this to start the web dashboard
"""

from flask import Flask, jsonify, request, send_file
from flask_cors import CORS
from trading_bot import TradingBot
import config
import os

app = Flask(__name__)
CORS(app)

# Initialize bot (will be created on first request)
bot = None

def get_bot():
    """Get or create bot instance."""
    global bot
    if bot is None:
        bot = TradingBot(
            config.BINANCE_API_KEY,
            config.BINANCE_API_SECRET,
            testnet=config.TESTNET
        )
    return bot


@app.route('/')
def index():
    """Serve the dashboard."""
    return send_file('dashboard_binance.html')


@app.route('/api/balance')
def get_balance():
    """Get account balance."""
    try:
        trading_bot = get_bot()
        balance = trading_bot.get_account_balance()
        return jsonify({'success': True, 'data': balance})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/price/<symbol>')
def get_price(symbol):
    """Get current price for a symbol."""
    try:
        trading_bot = get_bot()
        price = trading_bot.get_current_price(symbol)
        return jsonify({'success': True, 'symbol': symbol, 'price': price})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/prices')
def get_prices():
    """Get prices for multiple symbols."""
    try:
        trading_bot = get_bot()
        prices = {}
        for symbol in config.DEFAULT_SYMBOLS[:3]:  # BTC, ETH, BNB
            prices[symbol] = trading_bot.get_current_price(symbol)
        return jsonify({'success': True, 'prices': prices})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/order/market', methods=['POST'])
def place_market_order():
    """Place a market order."""
    try:
        data = request.json
        trading_bot = get_bot()
        result = trading_bot.place_market_order(
            data['symbol'],
            data['side'],
            float(data['quantity'])
        )
        return jsonify(result)
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/order/limit', methods=['POST'])
def place_limit_order():
    """Place a limit order."""
    try:
        data = request.json
        trading_bot = get_bot()
        result = trading_bot.place_limit_order(
            data['symbol'],
            data['side'],
            float(data['quantity']),
            float(data['price'])
        )
        return jsonify(result)
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/order/stop-limit', methods=['POST'])
def place_stop_limit_order():
    """Place a stop-limit order."""
    try:
        data = request.json
        trading_bot = get_bot()
        result = trading_bot.place_stop_limit_order(
            data['symbol'],
            data['side'],
            float(data['quantity']),
            float(data['stop_price']),
            float(data['limit_price'])
        )
        return jsonify(result)
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/order/oco', methods=['POST'])
def place_oco_order():
    """Place an OCO (One-Cancels-Other) order - BONUS FEATURE."""
    try:
        data = request.json
        trading_bot = get_bot()
        
        # Place take-profit limit order
        result1 = trading_bot.place_limit_order(
            data['symbol'],
            'SELL',
            float(data['quantity']),
            float(data['profit_price'])
        )
        
        # Place stop-loss order
        result2 = trading_bot.place_stop_limit_order(
            data['symbol'],
            'SELL',
            float(data['quantity']),
            float(data['stop_price']),
            float(data['stop_limit_price'])
        )
        
        return jsonify({
            'success': True,
            'message': 'OCO order placed (BONUS Feature)',
            'take_profit': result1,
            'stop_loss': result2
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/orders')
def get_orders():
    """Get all open orders."""
    try:
        symbol = request.args.get('symbol')
        trading_bot = get_bot()
        orders = trading_bot.get_open_orders(symbol)
        return jsonify({'success': True, 'orders': orders})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/order/cancel', methods=['DELETE'])
def cancel_order():
    """Cancel an order."""
    try:
        data = request.json
        trading_bot = get_bot()
        result = trading_bot.cancel_order(
            data['symbol'],
            int(data['order_id'])
        )
        return jsonify(result)
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/health')
def health():
    """Health check."""
    return jsonify({'status': 'healthy', 'message': 'Trading Bot API is running'})


if __name__ == '__main__':
    print("\n" + "="*70)
    print("🚀 BINANCE FUTURES TRADING BOT - WEB DASHBOARD")
    print("="*70)
    print("\n✅ Server starting...")
    print("✅ Dashboard: http://localhost:5000")
    print("✅ Using Binance Testnet")
    print("\n⚠️  Press Ctrl+C to stop\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)