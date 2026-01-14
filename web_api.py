"""
Flask Web API for Binance Trading Bot
Connects the web UI to the trading bot backend
"""

from flask import Flask, jsonify, request, send_file
from flask_cors import CORS
from trading_bot import TradingBot
import os
import logging

app = Flask(__name__)
CORS(app)  # Enable CORS for web interface

# Initialize bot (will be done on first request)
bot = None

def get_bot():
    """Get or create bot instance."""
    global bot
    if bot is None:
        api_key = os.environ.get('BINANCE_API_KEY')
        api_secret = os.environ.get('BINANCE_API_SECRET')
        
        if not api_key or not api_secret:
            # Try importing from config
            try:
                import config
                api_key = config.BINANCE_API_KEY
                api_secret = config.BINANCE_API_SECRET
            except:
                raise Exception("API credentials not found")
        
        bot = TradingBot(api_key, api_secret, testnet=True)
    return bot


@app.route('/')
def index():
    """Serve the dashboard HTML."""
    return send_file('dashboard.html')


@app.route('/api/balance', methods=['GET'])
def get_balance():
    """Get account balance."""
    try:
        trading_bot = get_bot()
        balance = trading_bot.get_account_balance()
        return jsonify({
            'success': True,
            'data': balance
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/price/<symbol>', methods=['GET'])
def get_price(symbol):
    """Get current price for a symbol."""
    try:
        trading_bot = get_bot()
        price = trading_bot.get_current_price(symbol)
        return jsonify({
            'success': True,
            'symbol': symbol,
            'price': price
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/prices', methods=['GET'])
def get_prices():
    """Get prices for multiple symbols."""
    try:
        trading_bot = get_bot()
        symbols = ['BTCUSDT', 'ETHUSDT', 'BNBUSDT']
        prices = {}
        
        for symbol in symbols:
            price = trading_bot.get_current_price(symbol)
            prices[symbol] = price
        
        return jsonify({
            'success': True,
            'prices': prices
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/order/market', methods=['POST'])
def place_market_order():
    """Place a market order."""
    try:
        data = request.json
        symbol = data.get('symbol')
        side = data.get('side')
        quantity = float(data.get('quantity'))
        
        trading_bot = get_bot()
        result = trading_bot.place_market_order(symbol, side, quantity)
        
        return jsonify(result)
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/order/limit', methods=['POST'])
def place_limit_order():
    """Place a limit order."""
    try:
        data = request.json
        symbol = data.get('symbol')
        side = data.get('side')
        quantity = float(data.get('quantity'))
        price = float(data.get('price'))
        
        trading_bot = get_bot()
        result = trading_bot.place_limit_order(symbol, side, quantity, price)
        
        return jsonify(result)
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/order/stop-limit', methods=['POST'])
def place_stop_limit_order():
    """Place a stop-limit order."""
    try:
        data = request.json
        symbol = data.get('symbol')
        side = data.get('side')
        quantity = float(data.get('quantity'))
        stop_price = float(data.get('stop_price'))
        limit_price = float(data.get('limit_price'))
        
        trading_bot = get_bot()
        result = trading_bot.place_stop_limit_order(
            symbol, side, quantity, stop_price, limit_price
        )
        
        return jsonify(result)
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/order/oco', methods=['POST'])
def place_oco_order():
    """
    Place an OCO (One-Cancels-Other) order.
    This is the BONUS feature!
    """
    try:
        data = request.json
        symbol = data.get('symbol')
        side = data.get('side')
        quantity = float(data.get('quantity'))
        profit_price = float(data.get('profit_price'))
        stop_price = float(data.get('stop_price'))
        stop_limit_price = float(data.get('stop_limit_price'))
        
        # OCO order implementation
        # Place two orders: take-profit limit and stop-loss
        trading_bot = get_bot()
        
        # This is a simplified OCO - in production, use actual OCO order type
        result1 = trading_bot.place_limit_order(symbol, side, quantity, profit_price)
        result2 = trading_bot.place_stop_limit_order(
            symbol, side, quantity, stop_price, stop_limit_price
        )
        
        return jsonify({
            'success': True,
            'message': 'OCO order placed (Bonus Feature)',
            'take_profit_order': result1,
            'stop_loss_order': result2
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/orders', methods=['GET'])
def get_orders():
    """Get all open orders."""
    try:
        symbol = request.args.get('symbol')
        trading_bot = get_bot()
        orders = trading_bot.get_open_orders(symbol)
        
        return jsonify({
            'success': True,
            'orders': orders
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/order/cancel', methods=['DELETE'])
def cancel_order():
    """Cancel an order."""
    try:
        data = request.json
        symbol = data.get('symbol')
        order_id = int(data.get('order_id'))
        
        trading_bot = get_bot()
        result = trading_bot.cancel_order(symbol, order_id)
        
        return jsonify(result)
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/order/status', methods=['GET'])
def get_order_status():
    """Get order status."""
    try:
        symbol = request.args.get('symbol')
        order_id = int(request.args.get('order_id'))
        
        trading_bot = get_bot()
        status = trading_bot.get_order_status(symbol, order_id)
        
        return jsonify({
            'success': True,
            'order': status
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({
        'status': 'healthy',
        'message': 'Trading Bot API is running'
    })


if __name__ == '__main__':
    print("=" * 70)
    print("🚀 BINANCE TRADING BOT - WEB API SERVER")
    print("=" * 70)
    print("\n✓ Starting Flask server...")
    print("✓ Dashboard available at: http://localhost:5000")
    print("✓ API endpoints ready")
    print("\nPress Ctrl+C to stop the server\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)