"""
Test script to verify bot functionality
Run this to check if everything is set up correctly
"""

import sys
import os


def check_python_version():
    """Check if Python version is compatible."""
    print("Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro} - OK")
        return True
    else:
        print(f"✗ Python {version.major}.{version.minor}.{version.micro} - Need Python 3.8+")
        return False


def check_dependencies():
    """Check if all required packages are installed."""
    print("\nChecking dependencies...")
    
    required_packages = {
        'binance': 'python-binance',
        'requests': 'requests',
        'urllib3': 'urllib3'
    }
    
    all_installed = True
    
    for package, display_name in required_packages.items():
        try:
            __import__(package)
            print(f"✓ {display_name} - Installed")
        except ImportError:
            print(f"✗ {display_name} - Missing")
            all_installed = False
    
    return all_installed


def check_files():
    """Check if all required files exist."""
    print("\nChecking project files...")
    
    required_files = [
        'trading_bot.py',
        'cli.py',
        'config.py',
        'requirements.txt',
        'README.md'
    ]
    
    all_exist = True
    
    for file in required_files:
        if os.path.exists(file):
            print(f"✓ {file} - Found")
        else:
            print(f"✗ {file} - Missing")
            all_exist = False
    
    return all_exist


def check_config():
    """Check if API credentials are configured."""
    print("\nChecking API configuration...")
    
    # Check environment variables
    api_key = os.environ.get('BINANCE_API_KEY')
    api_secret = os.environ.get('BINANCE_API_SECRET')
    
    if api_key and api_secret:
        print("✓ API credentials found in environment variables")
        return True
    
    # Check config file
    try:
        import config
        if hasattr(config, 'BINANCE_API_KEY') and hasattr(config, 'BINANCE_API_SECRET'):
            if config.BINANCE_API_KEY != "your_api_key_here":
                print("✓ API credentials found in config.py")
                return True
            else:
                print("⚠ API credentials not configured in config.py")
                print("  Please edit config.py or set environment variables")
                return False
    except ImportError:
        print("⚠ config.py not found")
        return False


def test_import():
    """Test if the bot can be imported."""
    print("\nTesting bot import...")
    
    try:
        from trading_bot import TradingBot
        print("✓ TradingBot imported successfully")
        return True
    except Exception as e:
        print(f"✗ Failed to import TradingBot: {str(e)}")
        return False


def main():
    """Run all checks."""
    print("=" * 70)
    print("BINANCE TRADING BOT - INSTALLATION TEST")
    print("=" * 70)
    
    checks = [
        ("Python Version", check_python_version),
        ("Dependencies", check_dependencies),
        ("Project Files", check_files),
        ("API Configuration", check_config),
        ("Bot Import", test_import)
    ]
    
    results = []
    
    for name, check_func in checks:
        result = check_func()
        results.append((name, result))
    
    # Summary
    print("\n" + "=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)
    
    all_passed = True
    for name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{name:.<50} {status}")
        if not result:
            all_passed = False
    
    print("=" * 70)
    
    if all_passed:
        print("\n✓ All checks passed! Your bot is ready to run.")
        print("\nNext steps:")
        print("1. Configure your API credentials (if not done)")
        print("2. Run: python cli.py")
        print("3. Start trading on testnet!")
    else:
        print("\n✗ Some checks failed. Please fix the issues above.")
        print("\nCommon solutions:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Configure API keys in config.py or environment variables")
        print("3. Make sure all files are present")
    
    print()


if __name__ == "__main__":
    main()