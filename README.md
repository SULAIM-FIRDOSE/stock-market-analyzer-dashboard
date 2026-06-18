# Stock Market Analyzer Dashboard

## Overview

A Python-based Stock Market Analyzer Dashboard built using Streamlit, Pandas, and Yahoo Finance.

The application allows users to analyze stocks, visualize trends, generate buy/sell signals, detect Golden Cross and Death Cross patterns, and download stock analysis reports.

## Features

* Real-time stock data using Yahoo Finance
* Interactive Streamlit dashboard
* 20-Day Moving Average (MA20)
* 50-Day Moving Average (MA50)
* BUY / SELL signal generation
* Golden Cross detection
* Death Cross detection
* Downloadable stock analysis reports
* Interactive stock charts
* Invalid stock symbol handling

## Technologies Used

* Python
* Streamlit
* Pandas
* Yahoo Finance (yfinance)

## Installation

```bash
git clone <repository-url>
cd StockMarketAnalyzer

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

streamlit run src/dashboard.py
```

## Example Symbols

* INFY.NS
* TCS.NS
* RELIANCE.NS
* HDFCBANK.NS

## Future Improvements

* RSI Indicator
* MACD Indicator
* Candlestick Charts
* Stock Comparison
* Machine Learning Price Prediction

## Author

Sulaim Firdose
