"""
Binance Futures Trading Bot - Testnet Implementation
Author: Your Name
Date: January 2026
Description: A comprehensive trading bot for Binance Futures Testnet with support for
             Market, Limit, and Stop-Limit orders.
"""

import logging
import time
from datetime import datetime
from typing import Dict, Optional, Tuple
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException


class TradingBot:
    """
    A professional trading bot for Binance Futures Testnet.
    
    Supports:
    - Market Orders (Buy/Sell at current price)
    - Limit Orders (Buy/Sell at specific price)
    - Stop-Limit Orders (Advanced conditional orders)
    """
    
    def __init__(self, api_key: str, api_secret: str, testnet: bool = True):
        """
        Initialize the trading bot.
        
        Args:
            api_key: Binance API Key
            api_secret: Binance API Secret
            testnet: Whether to use testnet (default: True)
        """
        self.api_key = api_key
        self.api_secret = api_secret
        self.testnet = testnet
        
        # Initialize logger
        self._setup_logger()
        
        try:
            # Initialize Binance client
            if testnet:
                self.client = Client(api_key, api_secret, testnet=True)
                self.client.API_URL = 'https://testnet.binancefuture.com'
                self.logger.info("✓ Connected to Binance Futures TESTNET")
            else:
                self.client = Client(api_key, api_secret)
                self.logger.info("✓ Connected to Binance Futures MAINNET")
            
            # Test connection
            self._test_connection()
            
        except Exception as e:
            self.logger.error(f"✗ Failed to initialize client: {str(e)}")
            raise
    
    def _setup_logger(self):
        """Setup comprehensive logging system."""
        # Create logs directory if it doesn't exist
        import os
        if not os.path.exists('logs'):
            os.makedirs('logs')
        
        # Create logger
        self.logger = logging.getLogger('TradingBot')
        self.logger.setLevel(logging.DEBUG)
        
        # Prevent duplicate handlers
        if self.logger.handlers:
            self.logger.handlers.clear()
        
        # File handler - detailed logs
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        fh = logging.FileHandler(f'logs/trading_bot_{timestamp}.log')
        fh.setLevel(logging.DEBUG)
        
        # Console handler - important messages only
        ch = logging.StreamHandler()
        ch.setLevel(logging.INFO)
        
        # Formatter
        formatter = logging.Formatter(
            '%(asctime)s | %(levelname)8s | %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        fh.setFormatter(formatter)
        ch.setFormatter(formatter)
        
        self.logger.addHandler(fh)
        self.logger.addHandler(ch)
        
        self.logger.info("=" * 70)
        self.logger.info("TRADING BOT INITIALIZED")
        self.logger.info("=" * 70)
    
    def _test_connection(self):
        """Test API connection."""
        try:
            server_time = self.client.futures_time()
            self.logger.info(f"✓ Server connection successful. Server time: {server_time['serverTime']}")
            return True
        except Exception as e:
            self.logger.error(f"✗ Connection test failed: {str(e)}")
            raise
    
    def _validate_symbol(self, symbol: str) -> bool:
        """
        Validate if trading symbol exists.
        
        Args:
            symbol: Trading pair symbol (e.g., 'BTCUSDT')
            
        Returns:
            bool: True if valid, False otherwise
        """
        try:
            exchange_info = self.client.futures_exchange_info()
            symbols = [s['symbol'] for s in exchange_info['symbols']]
            
            if symbol.upper() not in symbols:
                self.logger.error(f"✗ Invalid symbol: {symbol}")
                return False
            
            return True
        except Exception as e:
            self.logger.error(f"✗ Symbol validation failed: {str(e)}")
            return False
    
    def _validate_quantity(self, symbol: str, quantity: float) -> bool:
        """
        Validate if quantity meets minimum requirements.
        
        Args:
            symbol: Trading pair symbol
            quantity: Order quantity
            
        Returns:
            bool: True if valid, False otherwise
        """
        try:
            exchange_info = self.client.futures_exchange_info()
            
            for s in exchange_info['symbols']:
                if s['symbol'] == symbol.upper():
                    for f in s['filters']:
                        if f['filterType'] == 'LOT_SIZE':
                            min_qty = float(f['minQty'])
                            if quantity < min_qty:
                                self.logger.error(f"✗ Quantity {quantity} below minimum {min_qty}")
                                return False
            return True
        except Exception as e:
            self.logger.error(f"✗ Quantity validation failed: {str(e)}")
            return False
    
    def get_account_balance(self) -> Dict:
        """
        Get account balance information.
        
        Returns:
            Dict: Account balance details
        """
        try:
            self.logger.info("Fetching account balance...")
            account = self.client.futures_account()
            
            balance_info = {
                'total_wallet_balance': float(account['totalWalletBalance']),
                'total_unrealized_profit': float(account['totalUnrealizedProfit']),
                'total_margin_balance': float(account['totalMarginBalance']),
                'available_balance': float(account['availableBalance']),
                'assets': []
            }
            
            for asset in account['assets']:
                if float(asset['walletBalance']) > 0:
                    balance_info['assets'].append({
                        'asset': asset['asset'],
                        'wallet_balance': float(asset['walletBalance']),
                        'unrealized_profit': float(asset['unrealizedProfit']),
                        'available_balance': float(asset['availableBalance'])
                    })
            
            self.logger.info(f"✓ Account Balance: {balance_info['total_wallet_balance']} USDT")
            return balance_info
            
        except BinanceAPIException as e:
            self.logger.error(f"✗ Binance API Error: {e.message}")
            return {}
        except Exception as e:
            self.logger.error(f"✗ Failed to fetch balance: {str(e)}")
            return {}
    
    def get_current_price(self, symbol: str) -> Optional[float]:
        """
        Get current market price for a symbol.
        
        Args:
            symbol: Trading pair symbol
            
        Returns:
            float: Current price or None if failed
        """
        try:
            ticker = self.client.futures_symbol_ticker(symbol=symbol.upper())
            price = float(ticker['price'])
            self.logger.info(f"✓ Current {symbol} price: {price}")
            return price
        except Exception as e:
            self.logger.error(f"✗ Failed to get price for {symbol}: {str(e)}")
            return None
    
    def place_market_order(self, symbol: str, side: str, quantity: float) -> Dict:
        """
        Place a market order (executes immediately at current price).
        
        Args:
            symbol: Trading pair (e.g., 'BTCUSDT')
            side: 'BUY' or 'SELL'
            quantity: Amount to trade
            
        Returns:
            Dict: Order response details
        """
        symbol = symbol.upper()
        side = side.upper()
        
        self.logger.info(f"Placing MARKET {side} order: {quantity} {symbol}")
        
        # Validate inputs
        if not self._validate_symbol(symbol):
            return {'success': False, 'error': 'Invalid symbol'}
        
        if side not in ['BUY', 'SELL']:
            self.logger.error(f"✗ Invalid side: {side}. Must be BUY or SELL")
            return {'success': False, 'error': 'Invalid side'}
        
        if not self._validate_quantity(symbol, quantity):
            return {'success': False, 'error': 'Invalid quantity'}
        
        try:
            # Place market order
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type='MARKET',
                quantity=quantity
            )
            
            result = {
                'success': True,
                'order_id': order['orderId'],
                'symbol': order['symbol'],
                'side': order['side'],
                'type': order['type'],
                'quantity': float(order['origQty']),
                'status': order['status'],
                'time': datetime.fromtimestamp(order['updateTime'] / 1000).strftime('%Y-%m-%d %H:%M:%S')
            }
            
            self.logger.info(f"✓ MARKET ORDER EXECUTED | Order ID: {result['order_id']} | Status: {result['status']}")
            return result
            
        except BinanceAPIException as e:
            self.logger.error(f"✗ Binance API Error: {e.message} (Code: {e.code})")
            return {'success': False, 'error': e.message}
        except BinanceRequestException as e:
            self.logger.error(f"✗ Request Error: {str(e)}")
            return {'success': False, 'error': str(e)}
        except Exception as e:
            self.logger.error(f"✗ Unexpected error: {str(e)}")
            return {'success': False, 'error': str(e)}
    
    def place_limit_order(self, symbol: str, side: str, quantity: float, price: float) -> Dict:
        """
        Place a limit order (executes only at specified price or better).
        
        Args:
            symbol: Trading pair (e.g., 'BTCUSDT')
            side: 'BUY' or 'SELL'
            quantity: Amount to trade
            price: Limit price
            
        Returns:
            Dict: Order response details
        """
        symbol = symbol.upper()
        side = side.upper()
        
        self.logger.info(f"Placing LIMIT {side} order: {quantity} {symbol} @ {price}")
        
        # Validate inputs
        if not self._validate_symbol(symbol):
            return {'success': False, 'error': 'Invalid symbol'}
        
        if side not in ['BUY', 'SELL']:
            self.logger.error(f"✗ Invalid side: {side}. Must be BUY or SELL")
            return {'success': False, 'error': 'Invalid side'}
        
        if not self._validate_quantity(symbol, quantity):
            return {'success': False, 'error': 'Invalid quantity'}
        
        if price <= 0:
            self.logger.error(f"✗ Invalid price: {price}")
            return {'success': False, 'error': 'Invalid price'}
        
        try:
            # Place limit order
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type='LIMIT',
                timeInForce='GTC',  # Good Till Cancelled
                quantity=quantity,
                price=price
            )
            
            result = {
                'success': True,
                'order_id': order['orderId'],
                'symbol': order['symbol'],
                'side': order['side'],
                'type': order['type'],
                'quantity': float(order['origQty']),
                'price': float(order['price']),
                'status': order['status'],
                'time': datetime.fromtimestamp(order['updateTime'] / 1000).strftime('%Y-%m-%d %H:%M:%S')
            }
            
            self.logger.info(f"✓ LIMIT ORDER PLACED | Order ID: {result['order_id']} | Status: {result['status']}")
            return result
            
        except BinanceAPIException as e:
            self.logger.error(f"✗ Binance API Error: {e.message} (Code: {e.code})")
            return {'success': False, 'error': e.message}
        except BinanceRequestException as e:
            self.logger.error(f"✗ Request Error: {str(e)}")
            return {'success': False, 'error': str(e)}
        except Exception as e:
            self.logger.error(f"✗ Unexpected error: {str(e)}")
            return {'success': False, 'error': str(e)}
    
    def place_stop_limit_order(self, symbol: str, side: str, quantity: float, 
                               stop_price: float, limit_price: float) -> Dict:
        """
        Place a stop-limit order (triggers limit order when stop price is reached).
        
        Args:
            symbol: Trading pair (e.g., 'BTCUSDT')
            side: 'BUY' or 'SELL'
            quantity: Amount to trade
            stop_price: Price that triggers the order
            limit_price: Limit price once triggered
            
        Returns:
            Dict: Order response details
        """
        symbol = symbol.upper()
        side = side.upper()
        
        self.logger.info(f"Placing STOP-LIMIT {side} order: {quantity} {symbol} | Stop: {stop_price} | Limit: {limit_price}")
        
        # Validate inputs
        if not self._validate_symbol(symbol):
            return {'success': False, 'error': 'Invalid symbol'}
        
        if side not in ['BUY', 'SELL']:
            self.logger.error(f"✗ Invalid side: {side}. Must be BUY or SELL")
            return {'success': False, 'error': 'Invalid side'}
        
        if not self._validate_quantity(symbol, quantity):
            return {'success': False, 'error': 'Invalid quantity'}
        
        if stop_price <= 0 or limit_price <= 0:
            self.logger.error(f"✗ Invalid prices: Stop={stop_price}, Limit={limit_price}")
            return {'success': False, 'error': 'Invalid prices'}
        
        try:
            # Place stop-limit order
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type='STOP',
                timeInForce='GTC',
                quantity=quantity,
                price=limit_price,
                stopPrice=stop_price
            )
            
            result = {
                'success': True,
                'order_id': order['orderId'],
                'symbol': order['symbol'],
                'side': order['side'],
                'type': order['type'],
                'quantity': float(order['origQty']),
                'stop_price': float(order['stopPrice']),
                'limit_price': float(order['price']),
                'status': order['status'],
                'time': datetime.fromtimestamp(order['updateTime'] / 1000).strftime('%Y-%m-%d %H:%M:%S')
            }
            
            self.logger.info(f"✓ STOP-LIMIT ORDER PLACED | Order ID: {result['order_id']} | Status: {result['status']}")
            return result
            
        except BinanceAPIException as e:
            self.logger.error(f"✗ Binance API Error: {e.message} (Code: {e.code})")
            return {'success': False, 'error': e.message}
        except BinanceRequestException as e:
            self.logger.error(f"✗ Request Error: {str(e)}")
            return {'success': False, 'error': str(e)}
        except Exception as e:
            self.logger.error(f"✗ Unexpected error: {str(e)}")
            return {'success': False, 'error': str(e)}
    
    def get_open_orders(self, symbol: Optional[str] = None) -> list:
        """
        Get all open orders or for specific symbol.
        
        Args:
            symbol: Trading pair (optional)
            
        Returns:
            list: List of open orders
        """
        try:
            if symbol:
                orders = self.client.futures_get_open_orders(symbol=symbol.upper())
            else:
                orders = self.client.futures_get_open_orders()
            
            self.logger.info(f"✓ Found {len(orders)} open order(s)")
            return orders
            
        except Exception as e:
            self.logger.error(f"✗ Failed to fetch open orders: {str(e)}")
            return []
    
    def cancel_order(self, symbol: str, order_id: int) -> Dict:
        """
        Cancel an open order.
        
        Args:
            symbol: Trading pair
            order_id: Order ID to cancel
            
        Returns:
            Dict: Cancellation result
        """
        try:
            result = self.client.futures_cancel_order(
                symbol=symbol.upper(),
                orderId=order_id
            )
            
            self.logger.info(f"✓ Order {order_id} cancelled successfully")
            return {'success': True, 'result': result}
            
        except Exception as e:
            self.logger.error(f"✗ Failed to cancel order {order_id}: {str(e)}")
            return {'success': False, 'error': str(e)}
    
    def get_order_status(self, symbol: str, order_id: int) -> Dict:
        """
        Get status of a specific order.
        
        Args:
            symbol: Trading pair
            order_id: Order ID
            
        Returns:
            Dict: Order status details
        """
        try:
            order = self.client.futures_get_order(
                symbol=symbol.upper(),
                orderId=order_id
            )
            
            self.logger.info(f"✓ Order {order_id} status: {order['status']}")
            return order
            
        except Exception as e:
            self.logger.error(f"✗ Failed to get order status: {str(e)}")
            return {}


if __name__ == "__main__":
    print("This is the trading bot module. Run cli.py to start the interactive interface.")