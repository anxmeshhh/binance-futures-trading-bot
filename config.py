"""
Configuration file for Binance Trading Bot
Loads credentials from .env file for security
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Binance Testnet API Credentials (from .env)
BINANCE_API_KEY = os.getenv('BINANCE_API_KEY', 'your_api_key_here')
BINANCE_API_SECRET = os.getenv('BINANCE_API_SECRET', 'your_api_secret_here')

# Trading Settings
TESTNET = os.getenv('TESTNET', 'True').lower() == 'true'

# Default symbols for quick access
DEFAULT_SYMBOLS = [
    "BTCUSDT",
    "ETHUSDT",
    "BNBUSDT",
    "ADAUSDT",
    "SOLUSDT"
]

# Risk Management (optional - for future features)
MAX_POSITION_SIZE = 1000  # Maximum position size in USDT
RISK_PER_TRADE = 0.02  # 2% risk per trade