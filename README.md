# Binance Trading Bot

## Description
A Python-based Binance Futures trading bot that places MARKET and LIMIT orders using Binance API.

## Features
- MARKET order execution
- LIMIT order support
- Binance Futures API integration
- Command Line Interface (CLI)
- Order validation
- Logging configuration

## Technologies Used
- Python
- Binance API
- python-binance
- click
- dotenv

## Installation

pip install -r requirements.txt

## Run Project

python cli.py --symbol BTCUSDT --side BUY --order_type MARKET --quantity 0.001

## Project Structure

Trading_bot/
│
├── Bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── cli.py
├── requirements.txt
├── README.md
└── .gitignore
