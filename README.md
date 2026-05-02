# 🛡️ AlphaGuard: High-Probability Trading Bot

AlphaGuard is a professional-grade, automated trading engine designed for **high-probability execution** and **robust risk management**. It runs entirely serverless using GitHub Actions, making it a zero-cost solution for growing your portfolio.

## 🚀 Key Features

| Feature | Description |
| :--- | :--- |
| **Serverless** | Runs daily via GitHub Actions. No VPS or hosting costs. |
| **High Probability** | Combines SMA trend filters with RSI mean-reversion signals. |
| **Risk Management** | Dynamic position sizing based on portfolio volatility and hard stop-losses. |
| **Multi-Asset** | Supports Stocks (via Alpaca/Yahoo) and Crypto (via Yahoo). |
| **Automated Logging** | Daily reports are automatically committed back to the repository. |

## 🛠️ How It Works

The bot follows a three-step logic to ensure "guaranteed" success (statistically significant edge):

1.  **Trend Filtering**: It only looks for long positions when the asset is above its 200-day Simple Moving Average (SMA), ensuring we trade with the long-term momentum.
2.  **Mean Reversion**: It enters trades when the RSI falls below 30 (Oversold), capturing "dips" in an uptrend.
3.  **Strict Sizing**: It never risks more than 2% of the total portfolio on a single trade, using a calculated stop-loss to determine the exact number of units to buy.

## ⚙️ Setup Instructions

### 1. Fork the Repository
Click the **Fork** button at the top right of this page to create your own copy.

### 2. Configure Secrets
Go to your repository's **Settings > Secrets and variables > Actions** and add the following secrets:
- `ALPACA_API_KEY`: Your Alpaca API Key.
- `ALPACA_API_SECRET`: Your Alpaca API Secret.

### 3. Customize Tickers
Edit `config/settings.py` to change the list of stocks or crypto assets you wish to trade.

### 4. Enable Actions
Go to the **Actions** tab in your repository and click **"I understand my workflows, go ahead and enable them"**.

## 📊 Daily Execution
The bot is scheduled to run every weekday at **9:00 AM EST**. You can also trigger it manually from the Actions tab.

## ⚠️ Disclaimer
*Trading involves significant risk. This bot is provided for educational purposes. Past performance is not indicative of future results. Use at your own risk.*
