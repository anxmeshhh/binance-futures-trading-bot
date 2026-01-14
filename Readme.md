# 🚀 Binance Futures Trading Bot

> Professional trading bot with CLI and Web interfaces for Binance Futures Testnet

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0-green.svg)](https://flask.palletsprojects.com/)
[![Binance](https://img.shields.io/badge/Binance-Testnet-yellow.svg)](https://testnet.binancefuture.com)

## ✨ Features

**Core Trading:**
- ✅ Market Orders (instant execution)
- ✅ Limit Orders (set your price)
- ✅ Stop-Limit Orders (advanced risk management)
- ✅ OCO Orders (One-Cancels-Other) - **BONUS**

**Two Interfaces:**
- 🖥️ **Web Dashboard** - Modern dark UI with Binance theme
- 💻 **CLI Terminal** - Professional command-line interface

**Professional Features:**
- 📊 Real-time price tracking
- 💰 Account balance monitoring
- 📋 Order management (view, cancel, status)
- 📝 Comprehensive logging
- 🔒 Secure .env configuration
- ⚡ Real-time updates

---

## 🎯 Quick Start

### 1. Clone & Install
```bash
git clone https://github.com/yourusername/binance-futures-trading-bot.git
cd binance-futures-trading-bot
pip install -r requirements.txt
```

### 2. Configure API Keys
Create `.env` file:
```env
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_api_secret
TESTNET=True
```

Get keys: [testnet.binancefuture.com](https://testnet.binancefuture.com)

### 3. Run
**Web Dashboard:**
```bash
python app.py
# Open http://localhost:5000
```

**CLI Terminal:**
```bash
python cli_realistic.py
```

---

## 📸 Screenshots

### Web Dashboard (Binance Theme)
![Dashboard](screenshots/dashboard.png)
*Professional web interface with real-time updates*

### CLI Terminal
![CLI](screenshots/cli.png)
*Terminal interface with yellow/black Binance theme*

---

## 🏗️ Architecture

```
├── app.py                    # Flask web server
├── cli_realistic.py          # CLI interface
├── trading_bot.py            # Core trading engine
├── dashboard_binance.html    # Web UI
├── config.py                 # Configuration
├── .env                      # API credentials (not in repo)
└── logs/                     # Trading logs
```

---

## 🎨 Tech Stack

- **Backend:** Python, Flask, python-binance
- **Frontend:** HTML5, CSS3, Vanilla JavaScript
- **API:** Binance Futures Testnet
- **Security:** Environment variables (.env)

---

## 📋 Order Types Explained

| Type | Description | Use Case |
|------|-------------|----------|
| **Market** | Execute immediately at current price | Quick entry/exit |
| **Limit** | Execute only at specified price | Better price control |
| **Stop-Limit** | Trigger at stop price, execute at limit | Stop-loss protection |
| **OCO** | Two orders, one cancels other | Take profit + Stop loss |

---

## 🔒 Security

- ✅ API keys stored in `.env` (never committed)
- ✅ Testnet only (no real money)
- ✅ `.gitignore` configured for sensitive files
- ✅ Input validation on all orders
- ✅ Order confirmation before execution

---

## 📊 API Endpoints

```
GET  /                        # Dashboard
GET  /api/balance            # Account balance
GET  /api/prices             # Live prices
POST /api/order/market       # Market order
POST /api/order/limit        # Limit order
POST /api/order/stop-limit   # Stop-limit order
POST /api/order/oco          # OCO order (BONUS)
GET  /api/orders             # Open orders
DELETE /api/order/cancel     # Cancel order
```

---

## 🎯 What Makes This Special

### Beyond Requirements:
- ✨ **Two interfaces** (Web + CLI) instead of just one
- ✨ **OCO orders** (advanced risk management)
- ✨ **Real-time updates** (prices refresh every 5 seconds)
- ✨ **Professional UI** (Binance-themed dark mode)
- ✨ **Production-ready** (proper logging, error handling)

### Code Quality:
- 📝 Comprehensive documentation
- 🧪 Input validation
- 📊 Activity logging
- 🛡️ Error handling
- 🎨 Clean architecture

---

## 📝 Usage Examples

### Place Market Order (Web)
1. Open http://localhost:5000
2. Select "Market" tab
3. Choose BTC/USDT, BUY, 0.001
4. Click "Buy/Sell Market"
5. Done! ✅

### Place Limit Order (CLI)
1. Run `python cli_realistic.py`
2. Select option `[2]`
3. Enter: BTCUSDT, BUY, 0.001, 94000
4. Confirm: yes
5. Order placed! ✅

---

## 🧪 Testing

**Testnet = Fake Money = Safe!**

All trading happens on Binance Testnet:
- ✅ No real money at risk
- ✅ Free to experiment
- ✅ Learn without fear
- ✅ Perfect for testing

---

## 📦 Requirements

```txt
python-binance==1.0.19
flask==3.0.0
flask-cors==4.0.0
python-dotenv==1.0.0
requests==2.31.0
```

---

## 🤝 Author

**[Your Name]**
- GitHub: [@yourusername](https://github.com/anxmeshhh/)
- Email: guptaanimesh020@gmail.com
- Built for: Bajarangs & Prime Trade AI Internship

---

## 📄 License

This project is for educational purposes and internship assessment.

---

## 🙏 Acknowledgments

- Built for **Junior Python Developer** position at Bajarangs & Prime Trade AI
- Uses **Binance Futures Testnet** API
- Inspired by professional crypto trading platforms

---

## 🎯 Status

✅ **Complete** - All required features + bonuses implemented  
✅ **Tested** - Fully functional on Binance Testnet  
✅ **Documented** - Comprehensive guides included  
✅ **Production-ready** - Professional code quality  

---

<p align="center">
  <strong>Built with ❤️ for the future of trading</strong>
</p>
