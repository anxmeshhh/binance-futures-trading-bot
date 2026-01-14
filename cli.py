"""
Command Line Interface for Binance Trading Bot
Author: Your Name
Date: January 2026
Description: Interactive CLI for trading operations with colored output and validation
"""

import os
import sys
from getpass import getpass
from typing import Optional
from trading_bot import TradingBot


# ANSI color codes for terminal output
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


def print_header():
    """Print fancy header."""
    print("\n" + "=" * 70)
    print(f"{Colors.CYAN}{Colors.BOLD}   BINANCE FUTURES TRADING BOT - TESTNET   {Colors.ENDC}")
    print("=" * 70 + "\n")


def print_success(message: str):
    """Print success message in green."""
    print(f"{Colors.GREEN}✓ {message}{Colors.ENDC}")


def print_error(message: str):
    """Print error message in red."""
    print(f"{Colors.RED}✗ {message}{Colors.ENDC}")


def print_info(message: str):
    """Print info message in cyan."""
    print(f"{Colors.CYAN}ℹ {message}{Colors.ENDC}")


def print_warning(message: str):
    """Print warning message in yellow."""
    print(f"{Colors.YELLOW}⚠ {message}{Colors.ENDC}")


def print_menu():
    """Print main menu."""
    print(f"\n{Colors.BOLD}┌─── MAIN MENU ───────────────────────────────────────────┐{Colors.ENDC}")
    print(f"{Colors.BOLD}│{Colors.ENDC}")
    print(f"{Colors.BOLD}│{Colors.ENDC}  {Colors.CYAN}1.{Colors.ENDC} Place Market Order")
    print(f"{Colors.BOLD}│{Colors.ENDC}  {Colors.CYAN}2.{Colors.ENDC} Place Limit Order")
    print(f"{Colors.BOLD}│{Colors.ENDC}  {Colors.CYAN}3.{Colors.ENDC} Place Stop-Limit Order {Colors.YELLOW}(Advanced){Colors.ENDC}")
    print(f"{Colors.BOLD}│{Colors.ENDC}  {Colors.CYAN}4.{Colors.ENDC} Check Account Balance")
    print(f"{Colors.BOLD}│{Colors.ENDC}  {Colors.CYAN}5.{Colors.ENDC} Check Current Price")
    print(f"{Colors.BOLD}│{Colors.ENDC}  {Colors.CYAN}6.{Colors.ENDC} View Open Orders")
    print(f"{Colors.BOLD}│{Colors.ENDC}  {Colors.CYAN}7.{Colors.ENDC} Cancel Order")
    print(f"{Colors.BOLD}│{Colors.ENDC}  {Colors.CYAN}8.{Colors.ENDC} Check Order Status")
    print(f"{Colors.BOLD}│{Colors.ENDC}  {Colors.RED}9.{Colors.ENDC} Exit")
    print(f"{Colors.BOLD}│{Colors.ENDC}")
    print(f"{Colors.BOLD}└─────────────────────────────────────────────────────────┘{Colors.ENDC}\n")


def get_input(prompt: str, input_type: type = str, allow_empty: bool = False) -> Optional[any]:
    """
    Get validated user input.
    
    Args:
        prompt: Input prompt message
        input_type: Expected type (str, int, float)
        allow_empty: Whether empty input is allowed
        
    Returns:
        Validated input or None
    """
    while True:
        try:
            value = input(f"{Colors.CYAN}{prompt}{Colors.ENDC}").strip()
            
            if not value and allow_empty:
                return None
            
            if not value:
                print_error("Input cannot be empty. Please try again.")
                continue
            
            if input_type == str:
                return value
            elif input_type == int:
                return int(value)
            elif input_type == float:
                return float(value)
            else:
                return value
                
        except ValueError:
            print_error(f"Invalid input. Expected {input_type.__name__}.")
        except KeyboardInterrupt:
            print("\n")
            return None


def get_credentials() -> tuple:
    """
    Get API credentials from user or environment variables.
    
    Returns:
        tuple: (api_key, api_secret)
    """
    print_header()
    print(f"{Colors.BOLD}API CREDENTIALS{Colors.ENDC}")
    print("─" * 70)
    
    # Check environment variables first
    api_key = os.environ.get('BINANCE_API_KEY')
    api_secret = os.environ.get('BINANCE_API_SECRET')
    
    if api_key and api_secret:
        print_success("Credentials loaded from environment variables")
        return api_key, api_secret
    
    print_info("Enter your Binance Testnet API credentials")
    print(f"{Colors.YELLOW}(Get them from: https://testnet.binancefuture.com){Colors.ENDC}\n")
    
    api_key = get_input("API Key: ")
    if not api_key:
        return None, None
    
    api_secret = getpass(f"{Colors.CYAN}API Secret (hidden): {Colors.ENDC}")
    if not api_secret:
        return None, None
    
    return api_key, api_secret


def handle_market_order(bot: TradingBot):
    """Handle market order placement."""
    print(f"\n{Colors.BOLD}=== MARKET ORDER ==={Colors.ENDC}")
    
    symbol = get_input("Enter symbol (e.g., BTCUSDT): ", str)
    if not symbol:
        return
    
    side = get_input("Enter side (BUY/SELL): ", str).upper()
    if side not in ['BUY', 'SELL']:
        print_error("Invalid side. Must be BUY or SELL.")
        return
    
    quantity = get_input("Enter quantity: ", float)
    if not quantity or quantity <= 0:
        print_error("Invalid quantity.")
        return
    
    # Confirm order
    print(f"\n{Colors.YELLOW}Order Summary:{Colors.ENDC}")
    print(f"  Type: MARKET {side}")
    print(f"  Symbol: {symbol}")
    print(f"  Quantity: {quantity}")
    
    confirm = get_input("\nConfirm order? (yes/no): ", str).lower()
    if confirm not in ['yes', 'y']:
        print_warning("Order cancelled.")
        return
    
    # Place order
    print_info("Placing order...")
    result = bot.place_market_order(symbol, side, quantity)
    
    if result.get('success'):
        print_success("Order executed successfully!")
        print(f"\n{Colors.GREEN}Order Details:{Colors.ENDC}")
        print(f"  Order ID: {result['order_id']}")
        print(f"  Symbol: {result['symbol']}")
        print(f"  Side: {result['side']}")
        print(f"  Quantity: {result['quantity']}")
        print(f"  Status: {result['status']}")
        print(f"  Time: {result['time']}")
    else:
        print_error(f"Order failed: {result.get('error', 'Unknown error')}")


def handle_limit_order(bot: TradingBot):
    """Handle limit order placement."""
    print(f"\n{Colors.BOLD}=== LIMIT ORDER ==={Colors.ENDC}")
    
    symbol = get_input("Enter symbol (e.g., BTCUSDT): ", str)
    if not symbol:
        return
    
    # Show current price
    current_price = bot.get_current_price(symbol)
    if current_price:
        print(f"{Colors.CYAN}Current price: {current_price}{Colors.ENDC}")
    
    side = get_input("Enter side (BUY/SELL): ", str).upper()
    if side not in ['BUY', 'SELL']:
        print_error("Invalid side. Must be BUY or SELL.")
        return
    
    quantity = get_input("Enter quantity: ", float)
    if not quantity or quantity <= 0:
        print_error("Invalid quantity.")
        return
    
    price = get_input("Enter limit price: ", float)
    if not price or price <= 0:
        print_error("Invalid price.")
        return
    
    # Confirm order
    print(f"\n{Colors.YELLOW}Order Summary:{Colors.ENDC}")
    print(f"  Type: LIMIT {side}")
    print(f"  Symbol: {symbol}")
    print(f"  Quantity: {quantity}")
    print(f"  Price: {price}")
    
    confirm = get_input("\nConfirm order? (yes/no): ", str).lower()
    if confirm not in ['yes', 'y']:
        print_warning("Order cancelled.")
        return
    
    # Place order
    print_info("Placing order...")
    result = bot.place_limit_order(symbol, side, quantity, price)
    
    if result.get('success'):
        print_success("Order placed successfully!")
        print(f"\n{Colors.GREEN}Order Details:{Colors.ENDC}")
        print(f"  Order ID: {result['order_id']}")
        print(f"  Symbol: {result['symbol']}")
        print(f"  Side: {result['side']}")
        print(f"  Quantity: {result['quantity']}")
        print(f"  Price: {result['price']}")
        print(f"  Status: {result['status']}")
        print(f"  Time: {result['time']}")
    else:
        print_error(f"Order failed: {result.get('error', 'Unknown error')}")


def handle_stop_limit_order(bot: TradingBot):
    """Handle stop-limit order placement."""
    print(f"\n{Colors.BOLD}=== STOP-LIMIT ORDER ==={Colors.ENDC}")
    print_info("Stop-Limit: Triggers a limit order when stop price is reached")
    
    symbol = get_input("\nEnter symbol (e.g., BTCUSDT): ", str)
    if not symbol:
        return
    
    # Show current price
    current_price = bot.get_current_price(symbol)
    if current_price:
        print(f"{Colors.CYAN}Current price: {current_price}{Colors.ENDC}")
    
    side = get_input("Enter side (BUY/SELL): ", str).upper()
    if side not in ['BUY', 'SELL']:
        print_error("Invalid side. Must be BUY or SELL.")
        return
    
    quantity = get_input("Enter quantity: ", float)
    if not quantity or quantity <= 0:
        print_error("Invalid quantity.")
        return
    
    stop_price = get_input("Enter stop price (trigger price): ", float)
    if not stop_price or stop_price <= 0:
        print_error("Invalid stop price.")
        return
    
    limit_price = get_input("Enter limit price (execution price): ", float)
    if not limit_price or limit_price <= 0:
        print_error("Invalid limit price.")
        return
    
    # Confirm order
    print(f"\n{Colors.YELLOW}Order Summary:{Colors.ENDC}")
    print(f"  Type: STOP-LIMIT {side}")
    print(f"  Symbol: {symbol}")
    print(f"  Quantity: {quantity}")
    print(f"  Stop Price: {stop_price}")
    print(f"  Limit Price: {limit_price}")
    
    confirm = get_input("\nConfirm order? (yes/no): ", str).lower()
    if confirm not in ['yes', 'y']:
        print_warning("Order cancelled.")
        return
    
    # Place order
    print_info("Placing order...")
    result = bot.place_stop_limit_order(symbol, side, quantity, stop_price, limit_price)
    
    if result.get('success'):
        print_success("Order placed successfully!")
        print(f"\n{Colors.GREEN}Order Details:{Colors.ENDC}")
        print(f"  Order ID: {result['order_id']}")
        print(f"  Symbol: {result['symbol']}")
        print(f"  Side: {result['side']}")
        print(f"  Quantity: {result['quantity']}")
        print(f"  Stop Price: {result['stop_price']}")
        print(f"  Limit Price: {result['limit_price']}")
        print(f"  Status: {result['status']}")
        print(f"  Time: {result['time']}")
    else:
        print_error(f"Order failed: {result.get('error', 'Unknown error')}")


def handle_balance_check(bot: TradingBot):
    """Handle balance check."""
    print(f"\n{Colors.BOLD}=== ACCOUNT BALANCE ==={Colors.ENDC}")
    
    balance = bot.get_account_balance()
    
    if balance:
        print(f"\n{Colors.GREEN}Account Overview:{Colors.ENDC}")
        print(f"  Total Wallet Balance: {balance['total_wallet_balance']:.2f} USDT")
        print(f"  Available Balance: {balance['available_balance']:.2f} USDT")
        print(f"  Total Unrealized Profit: {balance['total_unrealized_profit']:.2f} USDT")
        print(f"  Total Margin Balance: {balance['total_margin_balance']:.2f} USDT")
        
        if balance['assets']:
            print(f"\n{Colors.CYAN}Assets:{Colors.ENDC}")
            for asset in balance['assets']:
                print(f"  {asset['asset']}:")
                print(f"    Wallet Balance: {asset['wallet_balance']:.8f}")
                print(f"    Available: {asset['available_balance']:.8f}")
    else:
        print_error("Failed to fetch balance information.")


def handle_price_check(bot: TradingBot):
    """Handle price check."""
    print(f"\n{Colors.BOLD}=== PRICE CHECK ==={Colors.ENDC}")
    
    symbol = get_input("Enter symbol (e.g., BTCUSDT): ", str)
    if not symbol:
        return
    
    price = bot.get_current_price(symbol)
    
    if price:
        print(f"\n{Colors.GREEN}Current Price:{Colors.ENDC}")
        print(f"  {symbol}: {price}")
    else:
        print_error("Failed to fetch price.")


def handle_open_orders(bot: TradingBot):
    """Handle viewing open orders."""
    print(f"\n{Colors.BOLD}=== OPEN ORDERS ==={Colors.ENDC}")
    
    symbol = get_input("Enter symbol (leave empty for all): ", str, allow_empty=True)
    
    orders = bot.get_open_orders(symbol)
    
    if orders:
        print(f"\n{Colors.GREEN}Found {len(orders)} open order(s):{Colors.ENDC}\n")
        for i, order in enumerate(orders, 1):
            print(f"{Colors.CYAN}Order #{i}:{Colors.ENDC}")
            print(f"  Order ID: {order['orderId']}")
            print(f"  Symbol: {order['symbol']}")
            print(f"  Side: {order['side']}")
            print(f"  Type: {order['type']}")
            print(f"  Quantity: {order['origQty']}")
            if 'price' in order:
                print(f"  Price: {order['price']}")
            if 'stopPrice' in order:
                print(f"  Stop Price: {order['stopPrice']}")
            print(f"  Status: {order['status']}")
            print()
    else:
        print_info("No open orders found.")


def handle_cancel_order(bot: TradingBot):
    """Handle order cancellation."""
    print(f"\n{Colors.BOLD}=== CANCEL ORDER ==={Colors.ENDC}")
    
    symbol = get_input("Enter symbol: ", str)
    if not symbol:
        return
    
    order_id = get_input("Enter order ID: ", int)
    if not order_id:
        return
    
    confirm = get_input(f"\nCancel order {order_id}? (yes/no): ", str).lower()
    if confirm not in ['yes', 'y']:
        print_warning("Cancellation aborted.")
        return
    
    result = bot.cancel_order(symbol, order_id)
    
    if result.get('success'):
        print_success(f"Order {order_id} cancelled successfully!")
    else:
        print_error(f"Failed to cancel order: {result.get('error', 'Unknown error')}")


def handle_order_status(bot: TradingBot):
    """Handle order status check."""
    print(f"\n{Colors.BOLD}=== ORDER STATUS ==={Colors.ENDC}")
    
    symbol = get_input("Enter symbol: ", str)
    if not symbol:
        return
    
    order_id = get_input("Enter order ID: ", int)
    if not order_id:
        return
    
    order = bot.get_order_status(symbol, order_id)
    
    if order:
        print(f"\n{Colors.GREEN}Order Details:{Colors.ENDC}")
        print(f"  Order ID: {order['orderId']}")
        print(f"  Symbol: {order['symbol']}")
        print(f"  Side: {order['side']}")
        print(f"  Type: {order['type']}")
        print(f"  Quantity: {order['origQty']}")
        if 'price' in order and order['price'] != '0':
            print(f"  Price: {order['price']}")
        if 'stopPrice' in order and order['stopPrice'] != '0':
            print(f"  Stop Price: {order['stopPrice']}")
        print(f"  Status: {order['status']}")
        print(f"  Executed Quantity: {order['executedQty']}")
    else:
        print_error("Failed to fetch order status.")


def main():
    """Main CLI loop."""
    try:
        # Get credentials
        api_key, api_secret = get_credentials()
        
        if not api_key or not api_secret:
            print_error("Credentials required to continue.")
            return
        
        # Initialize bot
        print_info("\nInitializing trading bot...")
        try:
            bot = TradingBot(api_key, api_secret, testnet=True)
            print_success("Bot initialized successfully!\n")
        except Exception as e:
            print_error(f"Failed to initialize bot: {str(e)}")
            return
        
        # Main loop
        while True:
            try:
                print_menu()
                choice = get_input("Select option (1-9): ", str)
                
                if choice == '1':
                    handle_market_order(bot)
                elif choice == '2':
                    handle_limit_order(bot)
                elif choice == '3':
                    handle_stop_limit_order(bot)
                elif choice == '4':
                    handle_balance_check(bot)
                elif choice == '5':
                    handle_price_check(bot)
                elif choice == '6':
                    handle_open_orders(bot)
                elif choice == '7':
                    handle_cancel_order(bot)
                elif choice == '8':
                    handle_order_status(bot)
                elif choice == '9':
                    print(f"\n{Colors.YELLOW}Exiting...{Colors.ENDC}")
                    print_success("Thank you for using the trading bot!\n")
                    break
                else:
                    print_error("Invalid option. Please select 1-9.")
                
                input(f"\n{Colors.CYAN}Press Enter to continue...{Colors.ENDC}")
                
            except KeyboardInterrupt:
                print(f"\n\n{Colors.YELLOW}Interrupted by user.{Colors.ENDC}")
                confirm = get_input("Exit program? (yes/no): ", str).lower()
                if confirm in ['yes', 'y']:
                    break
                    
    except Exception as e:
        print_error(f"Unexpected error: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()