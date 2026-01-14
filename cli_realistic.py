"""
Command Line Interface for Binance Trading Bot - REALISTIC BINANCE THEME
Yellow & Black professional exchange interface
"""

import os
import sys
from getpass import getpass
from typing import Optional
from trading_bot import TradingBot
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


# ANSI color codes - YELLOW & BLACK BINANCE THEME
class Colors:
    # Binance Yellow/Gold
    YELLOW = '\033[93m'
    GOLD = '\033[33m'
    BRIGHT_YELLOW = '\033[33;1m'
    
    # Supporting colors
    BLACK = '\033[30m'
    WHITE = '\033[97m'
    GRAY = '\033[90m'
    
    # Status colors
    GREEN = '\033[92m'
    RED = '\033[91m'
    
    # Background
    BG_BLACK = '\033[40m'
    BG_YELLOW = '\033[43m'
    
    # Formatting
    BOLD = '\033[1m'
    DIM = '\033[2m'
    UNDERLINE = '\033[4m'
    RESET = '\033[0m'


def print_banner():
    """Print Binance-style banner."""
    banner = f"""
{Colors.BRIGHT_YELLOW}╔════════════════════════════════════════════════════════════════════╗
║                                                                    ║
║  {Colors.BG_YELLOW}{Colors.BLACK}  BINANCE  {Colors.RESET}{Colors.BRIGHT_YELLOW}  F U T U R E S   T R A D I N G   B O T              ║
║                                                                    ║
║  {Colors.GOLD}█{Colors.RESET}{Colors.BRIGHT_YELLOW} Professional Trading Terminal                                  ║
║  {Colors.GOLD}█{Colors.RESET}{Colors.BRIGHT_YELLOW} Testnet Environment - Risk-Free Trading                       ║
║                                                                    ║
╚════════════════════════════════════════════════════════════════════╝{Colors.RESET}
"""
    print(banner)


def print_status_bar(status="CONNECTED", balance=None):
    """Print top status bar like real exchanges."""
    if balance:
        bal_str = f"Balance: {Colors.GREEN}{balance:.2f} USDT{Colors.RESET}"
    else:
        bal_str = "Balance: Loading..."
    
    status_color = Colors.GREEN if status == "CONNECTED" else Colors.RED
    
    print(f"{Colors.GRAY}{'─' * 70}{Colors.RESET}")
    print(f"{Colors.GOLD}●{Colors.RESET} Status: {status_color}{status}{Colors.RESET}  |  {bal_str}  |  {Colors.GRAY}Testnet Mode{Colors.RESET}")
    print(f"{Colors.GRAY}{'─' * 70}{Colors.RESET}\n")


def print_menu():
    """Print main menu - Binance style."""
    print(f"\n{Colors.BRIGHT_YELLOW}┌─ TRADING MENU ────────────────────────────────────────────────┐{Colors.RESET}")
    print(f"{Colors.BRIGHT_YELLOW}│{Colors.RESET}")
    print(f"{Colors.BRIGHT_YELLOW}│{Colors.RESET}  {Colors.GOLD}[1]{Colors.RESET} {Colors.WHITE}Market Order{Colors.RESET}       {Colors.GRAY}Execute instantly at market price{Colors.RESET}")
    print(f"{Colors.BRIGHT_YELLOW}│{Colors.RESET}  {Colors.GOLD}[2]{Colors.RESET} {Colors.WHITE}Limit Order{Colors.RESET}        {Colors.GRAY}Set your desired price{Colors.RESET}")
    print(f"{Colors.BRIGHT_YELLOW}│{Colors.RESET}  {Colors.GOLD}[3]{Colors.RESET} {Colors.WHITE}Stop-Limit{Colors.RESET}         {Colors.GRAY}Advanced conditional order{Colors.RESET}")
    print(f"{Colors.BRIGHT_YELLOW}│{Colors.RESET}")
    print(f"{Colors.BRIGHT_YELLOW}│{Colors.RESET}  {Colors.GOLD}[4]{Colors.RESET} {Colors.WHITE}Account Balance{Colors.RESET}    {Colors.GRAY}View wallet & positions{Colors.RESET}")
    print(f"{Colors.BRIGHT_YELLOW}│{Colors.RESET}  {Colors.GOLD}[5]{Colors.RESET} {Colors.WHITE}Market Prices{Colors.RESET}      {Colors.GRAY}Real-time ticker{Colors.RESET}")
    print(f"{Colors.BRIGHT_YELLOW}│{Colors.RESET}  {Colors.GOLD}[6]{Colors.RESET} {Colors.WHITE}Open Orders{Colors.RESET}        {Colors.GRAY}View & manage orders{Colors.RESET}")
    print(f"{Colors.BRIGHT_YELLOW}│{Colors.RESET}  {Colors.GOLD}[7]{Colors.RESET} {Colors.WHITE}Cancel Order{Colors.RESET}       {Colors.GRAY}Cancel specific order{Colors.RESET}")
    print(f"{Colors.BRIGHT_YELLOW}│{Colors.RESET}  {Colors.GOLD}[8]{Colors.RESET} {Colors.WHITE}Order Status{Colors.RESET}       {Colors.GRAY}Check order details{Colors.RESET}")
    print(f"{Colors.BRIGHT_YELLOW}│{Colors.RESET}")
    print(f"{Colors.BRIGHT_YELLOW}│{Colors.RESET}  {Colors.RED}[9]{Colors.RESET} {Colors.WHITE}Exit{Colors.RESET}               {Colors.GRAY}Close terminal{Colors.RESET}")
    print(f"{Colors.BRIGHT_YELLOW}│{Colors.RESET}")
    print(f"{Colors.BRIGHT_YELLOW}└───────────────────────────────────────────────────────────────┘{Colors.RESET}\n")


def print_success(message: str):
    """Print success message."""
    print(f"{Colors.GREEN}✓{Colors.RESET} {Colors.WHITE}{message}{Colors.RESET}")


def print_error(message: str):
    """Print error message."""
    print(f"{Colors.RED}✗{Colors.RESET} {Colors.WHITE}{message}{Colors.RESET}")


def print_info(message: str):
    """Print info message."""
    print(f"{Colors.GOLD}●{Colors.RESET} {Colors.WHITE}{message}{Colors.RESET}")


def print_warning(message: str):
    """Print warning message."""
    print(f"{Colors.YELLOW}⚠{Colors.RESET} {Colors.WHITE}{message}{Colors.RESET}")


def print_section_header(title: str):
    """Print section header."""
    print(f"\n{Colors.BRIGHT_YELLOW}{'═' * 70}{Colors.RESET}")
    print(f"{Colors.BRIGHT_YELLOW}{title.upper()}{Colors.RESET}")
    print(f"{Colors.BRIGHT_YELLOW}{'═' * 70}{Colors.RESET}\n")


def get_input(prompt: str, input_type: type = str, allow_empty: bool = False) -> Optional[any]:
    """Get validated user input."""
    while True:
        try:
            value = input(f"{Colors.GOLD}►{Colors.RESET} {Colors.WHITE}{prompt}{Colors.RESET} ").strip()
            
            if not value and allow_empty:
                return None
            
            if not value:
                print_error("Input cannot be empty. Please try again.")
                continue
            
            if input_type == str:
                return value.upper() if value.upper() in ['BUY', 'SELL', 'YES', 'NO', 'Y', 'N'] else value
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
    """Get API credentials from .env file or user input."""
    print_banner()
    
    # Try loading from .env first
    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_API_SECRET')
    
    if api_key and api_secret and api_key != 'your_api_key_here':
        print_success("API credentials loaded from .env file")
        return api_key, api_secret
    
    # Manual input
    print_section_header("API Configuration")
    print_info("Enter your Binance Testnet API credentials")
    print(f"{Colors.GRAY}Get them from: https://testnet.binancefuture.com{Colors.RESET}\n")
    
    api_key = get_input("API Key:")
    if not api_key:
        return None, None
    
    api_secret = getpass(f"{Colors.GOLD}►{Colors.RESET} {Colors.WHITE}API Secret (hidden):{Colors.RESET} ")
    if not api_secret:
        return None, None
    
    return api_key, api_secret


def print_order_box(order_type: str, details: dict):
    """Print order summary box."""
    print(f"\n{Colors.BRIGHT_YELLOW}┌─ ORDER SUMMARY ───────────────────────────────────────────────┐{Colors.RESET}")
    print(f"{Colors.BRIGHT_YELLOW}│{Colors.RESET}")
    print(f"{Colors.BRIGHT_YELLOW}│{Colors.RESET}  Type:     {Colors.GOLD}{order_type}{Colors.RESET}")
    for key, value in details.items():
        print(f"{Colors.BRIGHT_YELLOW}│{Colors.RESET}  {key:9} {Colors.WHITE}{value}{Colors.RESET}")
    print(f"{Colors.BRIGHT_YELLOW}│{Colors.RESET}")
    print(f"{Colors.BRIGHT_YELLOW}└───────────────────────────────────────────────────────────────┘{Colors.RESET}\n")


def handle_market_order(bot: TradingBot):
    """Handle market order placement."""
    print_section_header("Market Order - Instant Execution")
    
    symbol = get_input("Symbol (e.g., BTCUSDT):", str)
    if not symbol:
        return
    
    side = get_input("Side (BUY/SELL):", str)
    if side not in ['BUY', 'SELL']:
        print_error("Invalid side. Must be BUY or SELL.")
        return
    
    quantity = get_input("Quantity:", float)
    if not quantity or quantity <= 0:
        print_error("Invalid quantity.")
        return
    
    # Order summary
    print_order_box("MARKET", {
        "Symbol:": symbol,
        "Side:": f"{Colors.GREEN if side == 'BUY' else Colors.RED}{side}{Colors.RESET}",
        "Quantity:": quantity,
        "Price:": "Market Price"
    })
    
    confirm = get_input("Confirm order? (yes/no):", str)
    if confirm not in ['YES', 'Y']:
        print_warning("Order cancelled.")
        return
    
    # Place order
    print_info("Executing order...")
    result = bot.place_market_order(symbol, side, quantity)
    
    if result.get('success'):
        print_success("ORDER EXECUTED!")
        print(f"\n{Colors.BRIGHT_YELLOW}Order ID:{Colors.RESET} {Colors.WHITE}{result['order_id']}{Colors.RESET}")
        print(f"{Colors.BRIGHT_YELLOW}Status:{Colors.RESET}   {Colors.GREEN}{result['status']}{Colors.RESET}")
        print(f"{Colors.BRIGHT_YELLOW}Time:{Colors.RESET}     {Colors.GRAY}{result['time']}{Colors.RESET}\n")
    else:
        print_error(f"Order failed: {result.get('error', 'Unknown error')}")


def handle_limit_order(bot: TradingBot):
    """Handle limit order placement."""
    print_section_header("Limit Order - Set Your Price")
    
    symbol = get_input("Symbol (e.g., BTCUSDT):", str)
    if not symbol:
        return
    
    # Show current price
    current_price = bot.get_current_price(symbol)
    if current_price:
        print(f"{Colors.GOLD}Current Price:{Colors.RESET} {Colors.WHITE}${current_price:,.2f}{Colors.RESET}\n")
    
    side = get_input("Side (BUY/SELL):", str)
    if side not in ['BUY', 'SELL']:
        print_error("Invalid side. Must be BUY or SELL.")
        return
    
    quantity = get_input("Quantity:", float)
    if not quantity or quantity <= 0:
        print_error("Invalid quantity.")
        return
    
    price = get_input("Limit Price:", float)
    if not price or price <= 0:
        print_error("Invalid price.")
        return
    
    # Order summary
    print_order_box("LIMIT", {
        "Symbol:": symbol,
        "Side:": f"{Colors.GREEN if side == 'BUY' else Colors.RED}{side}{Colors.RESET}",
        "Quantity:": quantity,
        "Price:": f"${price:,.2f}"
    })
    
    confirm = get_input("Confirm order? (yes/no):", str)
    if confirm not in ['YES', 'Y']:
        print_warning("Order cancelled.")
        return
    
    # Place order
    print_info("Placing order...")
    result = bot.place_limit_order(symbol, side, quantity, price)
    
    if result.get('success'):
        print_success("ORDER PLACED!")
        print(f"\n{Colors.BRIGHT_YELLOW}Order ID:{Colors.RESET} {Colors.WHITE}{result['order_id']}{Colors.RESET}")
        print(f"{Colors.BRIGHT_YELLOW}Status:{Colors.RESET}   {Colors.YELLOW}{result['status']}{Colors.RESET}")
        print(f"{Colors.BRIGHT_YELLOW}Time:{Colors.RESET}     {Colors.GRAY}{result['time']}{Colors.RESET}\n")
    else:
        print_error(f"Order failed: {result.get('error', 'Unknown error')}")


def handle_stop_limit_order(bot: TradingBot):
    """Handle stop-limit order placement."""
    print_section_header("Stop-Limit Order - Advanced")
    
    symbol = get_input("Symbol (e.g., BTCUSDT):", str)
    if not symbol:
        return
    
    # Show current price
    current_price = bot.get_current_price(symbol)
    if current_price:
        print(f"{Colors.GOLD}Current Price:{Colors.RESET} {Colors.WHITE}${current_price:,.2f}{Colors.RESET}\n")
    
    side = get_input("Side (BUY/SELL):", str)
    if side not in ['BUY', 'SELL']:
        print_error("Invalid side. Must be BUY or SELL.")
        return
    
    quantity = get_input("Quantity:", float)
    if not quantity or quantity <= 0:
        print_error("Invalid quantity.")
        return
    
    stop_price = get_input("Stop Price (trigger):", float)
    if not stop_price or stop_price <= 0:
        print_error("Invalid stop price.")
        return
    
    limit_price = get_input("Limit Price (execution):", float)
    if not limit_price or limit_price <= 0:
        print_error("Invalid limit price.")
        return
    
    # Order summary
    print_order_box("STOP-LIMIT", {
        "Symbol:": symbol,
        "Side:": f"{Colors.GREEN if side == 'BUY' else Colors.RED}{side}{Colors.RESET}",
        "Quantity:": quantity,
        "Stop:": f"${stop_price:,.2f}",
        "Limit:": f"${limit_price:,.2f}"
    })
    
    confirm = get_input("Confirm order? (yes/no):", str)
    if confirm not in ['YES', 'Y']:
        print_warning("Order cancelled.")
        return
    
    # Place order
    print_info("Placing order...")
    result = bot.place_stop_limit_order(symbol, side, quantity, stop_price, limit_price)
    
    if result.get('success'):
        print_success("STOP-LIMIT ORDER PLACED!")
        print(f"\n{Colors.BRIGHT_YELLOW}Order ID:{Colors.RESET} {Colors.WHITE}{result['order_id']}{Colors.RESET}")
        print(f"{Colors.BRIGHT_YELLOW}Status:{Colors.RESET}   {Colors.YELLOW}{result['status']}{Colors.RESET}")
        print(f"{Colors.BRIGHT_YELLOW}Time:{Colors.RESET}     {Colors.GRAY}{result['time']}{Colors.RESET}\n")
    else:
        print_error(f"Order failed: {result.get('error', 'Unknown error')}")


def handle_balance_check(bot: TradingBot):
    """Handle balance check."""
    print_section_header("Account Balance")
    
    balance = bot.get_account_balance()
    
    if balance:
        print(f"{Colors.BRIGHT_YELLOW}┌─ WALLET OVERVIEW ─────────────────────────────────────────────┐{Colors.RESET}")
        print(f"{Colors.BRIGHT_YELLOW}│{Colors.RESET}")
        print(f"{Colors.BRIGHT_YELLOW}│{Colors.RESET}  {Colors.GOLD}Total Balance:{Colors.RESET}      {Colors.GREEN}{balance['total_wallet_balance']:>20,.2f} USDT{Colors.RESET}")
        print(f"{Colors.BRIGHT_YELLOW}│{Colors.RESET}  {Colors.GOLD}Available:{Colors.RESET}          {Colors.WHITE}{balance['available_balance']:>20,.2f} USDT{Colors.RESET}")
        print(f"{Colors.BRIGHT_YELLOW}│{Colors.RESET}  {Colors.GOLD}Unrealized PNL:{Colors.RESET}     {Colors.GREEN if balance['total_unrealized_profit'] >= 0 else Colors.RED}{balance['total_unrealized_profit']:>+20,.2f} USDT{Colors.RESET}")
        print(f"{Colors.BRIGHT_YELLOW}│{Colors.RESET}  {Colors.GOLD}Margin Balance:{Colors.RESET}     {Colors.WHITE}{balance['total_margin_balance']:>20,.2f} USDT{Colors.RESET}")
        print(f"{Colors.BRIGHT_YELLOW}│{Colors.RESET}")
        print(f"{Colors.BRIGHT_YELLOW}└───────────────────────────────────────────────────────────────┘{Colors.RESET}\n")
    else:
        print_error("Failed to fetch balance information.")


def handle_price_check(bot: TradingBot):
    """Handle price check."""
    print_section_header("Market Prices")
    
    symbol = get_input("Symbol (e.g., BTCUSDT):", str)
    if not symbol:
        return
    
    price = bot.get_current_price(symbol)
    
    if price:
        print(f"\n{Colors.BRIGHT_YELLOW}{symbol}:{Colors.RESET} {Colors.GREEN}${price:,.2f}{Colors.RESET}\n")
    else:
        print_error("Failed to fetch price.")


def handle_open_orders(bot: TradingBot):
    """Handle viewing open orders."""
    print_section_header("Open Orders")
    
    symbol = get_input("Symbol (leave empty for all):", str, allow_empty=True)
    
    orders = bot.get_open_orders(symbol)
    
    if orders:
        print(f"{Colors.GREEN}Found {len(orders)} open order(s):{Colors.RESET}\n")
        for i, order in enumerate(orders, 1):
            side_color = Colors.GREEN if order['side'] == 'BUY' else Colors.RED
            print(f"{Colors.BRIGHT_YELLOW}Order #{i}:{Colors.RESET}")
            print(f"  {Colors.GOLD}ID:{Colors.RESET} {order['orderId']}")
            print(f"  {Colors.GOLD}Symbol:{Colors.RESET} {order['symbol']}")
            print(f"  {Colors.GOLD}Side:{Colors.RESET} {side_color}{order['side']}{Colors.RESET}")
            print(f"  {Colors.GOLD}Type:{Colors.RESET} {order['type']}")
            print(f"  {Colors.GOLD}Quantity:{Colors.RESET} {order['origQty']}")
            if 'price' in order and order['price'] != '0':
                print(f"  {Colors.GOLD}Price:{Colors.RESET} ${float(order['price']):,.2f}")
            print(f"  {Colors.GOLD}Status:{Colors.RESET} {Colors.YELLOW}{order['status']}{Colors.RESET}")
            print()
    else:
        print_info("No open orders found.")


def handle_cancel_order(bot: TradingBot):
    """Handle order cancellation."""
    print_section_header("Cancel Order")
    
    symbol = get_input("Symbol:", str)
    if not symbol:
        return
    
    order_id = get_input("Order ID:", int)
    if not order_id:
        return
    
    confirm = get_input(f"Cancel order {order_id}? (yes/no):", str)
    if confirm not in ['YES', 'Y']:
        print_warning("Cancellation aborted.")
        return
    
    result = bot.cancel_order(symbol, order_id)
    
    if result.get('success'):
        print_success(f"Order {order_id} cancelled successfully!")
    else:
        print_error(f"Failed to cancel order: {result.get('error', 'Unknown error')}")


def handle_order_status(bot: TradingBot):
    """Handle order status check."""
    print_section_header("Order Status")
    
    symbol = get_input("Symbol:", str)
    if not symbol:
        return
    
    order_id = get_input("Order ID:", int)
    if not order_id:
        return
    
    order = bot.get_order_status(symbol, order_id)
    
    if order:
        side_color = Colors.GREEN if order['side'] == 'BUY' else Colors.RED
        print(f"\n{Colors.BRIGHT_YELLOW}Order Details:{Colors.RESET}")
        print(f"  {Colors.GOLD}ID:{Colors.RESET} {order['orderId']}")
        print(f"  {Colors.GOLD}Symbol:{Colors.RESET} {order['symbol']}")
        print(f"  {Colors.GOLD}Side:{Colors.RESET} {side_color}{order['side']}{Colors.RESET}")
        print(f"  {Colors.GOLD}Type:{Colors.RESET} {order['type']}")
        print(f"  {Colors.GOLD}Quantity:{Colors.RESET} {order['origQty']}")
        if 'price' in order and order['price'] != '0':
            print(f"  {Colors.GOLD}Price:{Colors.RESET} ${float(order['price']):,.2f}")
        print(f"  {Colors.GOLD}Status:{Colors.RESET} {Colors.YELLOW}{order['status']}{Colors.RESET}")
        print(f"  {Colors.GOLD}Executed:{Colors.RESET} {order['executedQty']}\n")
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
            
            # Get initial balance
            balance_info = bot.get_account_balance()
            initial_balance = balance_info.get('total_wallet_balance', 0) if balance_info else 0
            
            print_success("Bot initialized successfully!\n")
            
        except Exception as e:
            print_error(f"Failed to initialize bot: {str(e)}")
            return
        
        # Main loop
        while True:
            try:
                print_status_bar("CONNECTED", initial_balance)
                print_menu()
                choice = get_input("Select option [1-9]:", str)
                
                if choice == '1':
                    handle_market_order(bot)
                elif choice == '2':
                    handle_limit_order(bot)
                elif choice == '3':
                    handle_stop_limit_order(bot)
                elif choice == '4':
                    handle_balance_check(bot)
                    balance_info = bot.get_account_balance()
                    if balance_info:
                        initial_balance = balance_info.get('total_wallet_balance', initial_balance)
                elif choice == '5':
                    handle_price_check(bot)
                elif choice == '6':
                    handle_open_orders(bot)
                elif choice == '7':
                    handle_cancel_order(bot)
                elif choice == '8':
                    handle_order_status(bot)
                elif choice == '9':
                    print(f"\n{Colors.BRIGHT_YELLOW}{'═' * 70}{Colors.RESET}")
                    print(f"{Colors.GOLD}Thank you for using Binance Futures Trading Bot!{Colors.RESET}")
                    print(f"{Colors.BRIGHT_YELLOW}{'═' * 70}{Colors.RESET}\n")
                    break
                else:
                    print_error("Invalid option. Please select 1-9.")
                
                input(f"\n{Colors.GRAY}Press Enter to continue...{Colors.RESET}")
                print("\n" * 2)  # Clear space
                
            except KeyboardInterrupt:
                print(f"\n\n{Colors.YELLOW}Interrupted by user.{Colors.RESET}")
                confirm = get_input("Exit program? (yes/no):", str)
                if confirm in ['YES', 'Y']:
                    break
                    
    except Exception as e:
        print_error(f"Unexpected error: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()