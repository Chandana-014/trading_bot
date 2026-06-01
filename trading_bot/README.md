# Binance Futures Testnet Trading Bot

## Overview

A Python CLI application that places BUY and SELL MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

## Features

* Place MARKET orders
* Place LIMIT orders
* BUY and SELL support
* Command-line interface using Click
* Input validation
* Request and response logging
* Exception handling

## Project Structure

trading_bot/

├── bot/

│ ├── **init**.py

│ ├── client.py

│ ├── orders.py

│ ├── validators.py

│ └── logging_config.py

├── logs/

├── cli.py

├── .env

├── requirements.txt

└── README.md

## Setup

1. Install Python 3.x

2. Install dependencies

pip install -r requirements.txt

3. Create a .env file

API_KEY=your_binance_api_key

API_SECRET=your_binance_api_secret

4. Use Binance Futures Testnet credentials

Base URL:

https://testnet.binancefuture.com

## Run Examples

MARKET BUY

python cli.py --symbol BTCUSDT --side BUY --order_type MARKET --quantity 0.001

LIMIT SELL

python cli.py --symbol BTCUSDT --side SELL --order_type LIMIT --quantity 0.001 --price 100000

## Assumptions

* User has a Binance Futures Testnet account.
* Valid API credentials are stored in the .env file.
* Symbols used are supported by Binance Futures Testnet.
* Quantity and price values are valid according to Binance Futures trading rules.
