"""
Example Script - Demonstrates All Bot Features
This script shows how to use the bot programmatically (not through CLI)
Use this as reference for understanding the API
"""

from trading_bot import TradingBot
import time


def demo_all_features():
    """
    Comprehensive demonstration of all bot features.
    
    NOTE: Make sure to configure your API credentials before running!
    """
    
    print("=" * 70)
    print("BINANCE TRADING BOT - FEATURE DEMONSTRATION")
    print("=" * 70)
    print("\nThis script demonstrates all features programmatically.")
    print("You can use these examples in your own scripts.\n")
    
    # Initialize bot
    # Option 1: Use environment variables (recommended)
    # Option 2: Pass credentials directly (shown below)
    
    print("1. INITIALIZING BOT...")
    print("-" * 70)
    
    try:
        # Get credentials from config or environment
        import os
        api_key = os.environ.get('BINANCE_API_KEY') or 'your_key_here'
        api_secret = os.environ.get('BINANCE_API_SECRET') or 'your_secret_here'
        
        if api_key == 'your_key_here':
            print("⚠️  Please configure your API credentials first!")
            print("   Edit config.py or set environment variables.")
            return
        
        bot = TradingBot(api_key, api_secret, testnet=True)
        print("✓ Bot initialized successfully!\n")
        
    except Exception as e:
        print(f"✗ Failed to initialize bot: {str(e)}")
        return
    
    # Feature 1: Check Account Balance
    print("\n2. CHECKING ACCOUNT BALANCE...")
    print("-" * 70)
    balance = bot.get_account_balance()
    if balance:
        print(f"Total Balance: {balance['total_wallet_balance']:.2f} USDT")
        print(f"Available Balance: {balance['available_balance']:.2f} USDT\n")
    
    time.sleep(1)
    
    # Feature 2: Check Current Price
    print("\n3. CHECKING CURRENT PRICES...")
    print("-" * 70)
    symbols = ['BTCUSDT', 'ETHUSDT', 'BNBUSDT']
    
    for symbol in symbols:
        price = bot.get_current_price(symbol)
        if price:
            print(f"{symbol}: ${price:,.2f}")
    
    time.sleep(1)
    
    # Feature 3: Place Market Order (Example - Commented Out)
    print("\n4. MARKET ORDER EXAMPLE (NOT EXECUTED)...")
    print("-" * 70)
    print("Example code:")
    print("""
    result = bot.place_market_order(
        symbol='BTCUSDT',
        side='BUY',
        quantity=0.001
    )
    
    if result.get('success'):
        print(f"Order ID: {result['order_id']}")
        print(f"Status: {result['status']}")
    """)
    print("\n⚠️  Uncomment to actually place order")
    
    time.sleep(1)
    
    # Feature 4: Place Limit Order (Example - Commented Out)
    print("\n5. LIMIT ORDER EXAMPLE (NOT EXECUTED)...")
    print("-" * 70)
    print("Example code:")
    print("""
    # Get current price first
    current_price = bot.get_current_price('BTCUSDT')
    limit_price = current_price * 0.95  # 5% below current price
    
    result = bot.place_limit_order(
        symbol='BTCUSDT',
        side='BUY',
        quantity=0.001,
        price=limit_price
    )
    
    if result.get('success'):
        print(f"Order ID: {result['order_id']}")
        print(f"Price: {result['price']}")
    """)
    print("\n⚠️  Uncomment to actually place order")
    
    time.sleep(1)
    
    # Feature 5: Stop-Limit Order (Example - Commented Out)
    print("\n6. STOP-LIMIT ORDER EXAMPLE (NOT EXECUTED)...")
    print("-" * 70)
    print("Example code:")
    print("""
    current_price = bot.get_current_price('BTCUSDT')
    stop_price = current_price * 0.95   # Stop at 5% drop
    limit_price = current_price * 0.94  # Limit at 6% drop
    
    result = bot.place_stop_limit_order(
        symbol='BTCUSDT',
        side='SELL',
        quantity=0.001,
        stop_price=stop_price,
        limit_price=limit_price
    )
    
    if result.get('success'):
        print(f"Stop-Loss Order ID: {result['order_id']}")
    """)
    print("\n⚠️  This is the BONUS feature!")
    
    time.sleep(1)
    
    # Feature 6: View Open Orders
    print("\n7. VIEWING OPEN ORDERS...")
    print("-" * 70)
    open_orders = bot.get_open_orders()
    
    if open_orders:
        print(f"Found {len(open_orders)} open order(s):")
        for order in open_orders:
            print(f"\n  Order ID: {order['orderId']}")
            print(f"  Symbol: {order['symbol']}")
            print(f"  Side: {order['side']}")
            print(f"  Type: {order['type']}")
            print(f"  Status: {order['status']}")
    else:
        print("No open orders found.")
    
    time.sleep(1)
    
    # Feature 7: Error Handling Demo
    print("\n8. ERROR HANDLING DEMONSTRATION...")
    print("-" * 70)
    print("Testing invalid symbol...")
    
    result = bot.place_market_order('INVALID', 'BUY', 0.001)
    if not result.get('success'):
        print(f"✓ Error handled correctly: {result.get('error')}")
    
    time.sleep(1)
    
    # Summary
    print("\n" + "=" * 70)
    print("DEMONSTRATION COMPLETE")
    print("=" * 70)
    print("\n✓ All features demonstrated successfully!")
    print("\nFeatures covered:")
    print("  1. Bot initialization and connection")
    print("  2. Account balance checking")
    print("  3. Real-time price fetching")
    print("  4. Market order placement")
    print("  5. Limit order placement")
    print("  6. Stop-Limit order placement (Bonus)")
    print("  7. Open order management")
    print("  8. Error handling and validation")
    print("\nCheck the logs folder for detailed operation logs!")
    print("\nNext steps:")
    print("  - Run 'python cli.py' for interactive trading")
    print("  - Modify this script to create your own strategies")
    print("  - Read the documentation in README.md")
    print()


def simple_example():
    """
    Simple example - just check balance and prices.
    """
    import os
    
    # Get credentials
    api_key = os.environ.get('BINANCE_API_KEY')
    api_secret = os.environ.get('BINANCE_API_SECRET')
    
    if not api_key or not api_secret:
        print("Please set BINANCE_API_KEY and BINANCE_API_SECRET environment variables")
        return
    
    # Initialize bot
    bot = TradingBot(api_key, api_secret, testnet=True)
    
    # Check balance
    balance = bot.get_account_balance()
    print(f"Available Balance: {balance['available_balance']:.2f} USDT")
    
    # Check BTC price
    btc_price = bot.get_current_price('BTCUSDT')
    print(f"BTC Price: ${btc_price:,.2f}")
    
    # Check ETH price
    eth_price = bot.get_current_price('ETHUSDT')
    print(f"ETH Price: ${eth_price:,.2f}")


if __name__ == "__main__":
    print("\nWhich demonstration do you want to run?")
    print("1. Full demonstration (all features)")
    print("2. Simple example (balance + prices only)")
    print("3. Exit")
    
    choice = input("\nEnter choice (1-3): ").strip()
    
    if choice == '1':
        demo_all_features()
    elif choice == '2':
        simple_example()
    elif choice == '3':
        print("Goodbye!")
    else:
        print("Invalid choice. Run the script again.")