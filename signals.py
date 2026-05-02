# AlphaGuard Configuration Settings

# Tickers to monitor (Stocks or Crypto)
# Use yfinance format (e.g., 'AAPL', 'BTC-USD')
TICKERS = ['AAPL', 'MSFT', 'GOOGL', 'AMZN', 'TSLA', 'NVDA', 'BTC-USD', 'ETH-USD']

# Risk Management Parameters
MAX_PORTFOLIO_RISK = 0.02  # Max 2% risk per trade
STOP_LOSS_PCT = 0.05      # 5% hard stop loss
TAKE_PROFIT_PCT = 0.10     # 10% take profit target

# Strategy Parameters
RSI_PERIOD = 14
RSI_OVERBOUGHT = 70
RSI_OVERSOLD = 30
SMA_FAST = 50
SMA_SLOW = 200

# API Settings (To be populated via Environment Variables)
# These should be set in GitHub Secrets
API_KEY = ""
API_SECRET = ""
BASE_URL = "https://paper-api.alpaca.markets" # Default to paper trading
