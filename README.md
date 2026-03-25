# Binance Futures Trading Bot (Testnet)

## 📌 Overview

This is a Python-based CLI trading bot that interacts with the Binance Futures Testnet (USDT-M).
It supports placing Market and Limit orders with proper validation, logging, and error handling.
---
## ⚙️ Setup Instructions
1. Clone the repository:
```
git clone <your-repo-link>
cd trading_bot
```
2. Create virtual environment:
```
python -m venv venv
venv\Scripts\activate
```
3. Install dependencies:
```
pip install -r requirements.txt
```
4. Create `.env` file:

```
BINANCE_API_KEY=your_api_key
BINANCE_SECRET_KEY=your_secret_key
BASE_URL=https://testnet.binancefuture.com
```
---

## 🚀 Usage

### 🔹 Market Order

```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```
### 🔹 Limit Order
```
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 70000
```
---
## 📊 Example Output
```
========================
 ORDER SUMMARY
========================
Symbol   : BTCUSDT
Side     : BUY
Type     : MARKET
Quantity : 0.01
========================

Order ID     : 12992417491
Status       : NEW
Executed Qty : 0.000
Avg Price    : 0.00

Success: Order placed successfully
```
---
## 🧠 Features
* ✅ Market & Limit order execution
* ✅ BUY / SELL support
* ✅ CLI interface using argparse
* ✅ Input validation
* ✅ Structured logging (requests, responses, errors)
* ✅ Error handling (API + validation + network)
---
## 🏗️ Project Structure
```
trading_bot/
│
├── bot/
│   ├── client.py        # Binance API wrapper
│   ├── orders.py        # Order execution logic
│   ├── validators.py    # Input validation
│   ├── logging_config.py
│
├── cli.py               # CLI entry point
├── requirements.txt
├── README.md
```
---
## 📁 Logging
All API interactions are logged in:
```
bot.log
```
Includes:

* API requests
* API responses
* Errors
---
## ⚠️ Notes
* Uses Binance Futures Testnet (not real trading)
* Orders may remain in "NEW" status due to low testnet liquidity
---
## 📦 Dependencies
* python-binance
* python-dotenv
---
## ✅ Assumptions
* Valid Binance Testnet API credentials are provided
* Internet connection is available
* Symbol exists on Binance Futures
---
## 🎯 Demo

* ✔ Market order executed successfully
* ✔ Limit order placed successfully
* ✔ Logs generated and stored
