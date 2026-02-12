# Binance Futures Testnet Trading Bot

A simple CLI-based Python trading bot that places Market, Limit, and Stop-Limit orders on Binance Futures Testnet.

## Features
- Market orders
- Limit orders
- Stop-Limit orders (bonus feature)
- CLI input validation
- Structured modular code
- Logging of requests, responses, and errors

---

## Setup

1. Clone or download the repository.
2. Install dependencies:

pip install -r requirements.txt

3. Add your Binance Futures Testnet API keys inside `cli.py`.

Testnet URL:
https://testnet.binancefuture.com

---

## Usage

### Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.02

### Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.02 --price 68000

### Stop-Limit Order (Bonus)
python cli.py --symbol BTCUSDT --side SELL --type STOP_LIMIT --quantity 0.02 --price 67500 --stop_price 67800

---

## Logs
All API requests, responses, and errors are saved to:

bot.log

---

## Assumptions
- Binance Futures Testnet account is active
- API keys are valid
- Testnet account has sufficient balance
