import os
import logging
from config.settings import TICKERS, MAX_PORTFOLIO_RISK, STOP_LOSS_PCT
from src.data.fetcher import DataFetcher
from src.strategy.signals import StrategyEngine
from src.execution.risk_manager import RiskManager

# Setup Logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger("AlphaGuard")

def run_bot():
    logger.info("Starting AlphaGuard Trading Bot...")
    
    # Initialize components
    fetcher = DataFetcher(TICKERS)
    strategy = StrategyEngine()
    risk_mgr = RiskManager(MAX_PORTFOLIO_RISK, STOP_LOSS_PCT)
    
    # Mock Portfolio Value (In real usage, fetch from API)
    portfolio_value = 10000.0 
    
    # Fetch Data
    full_data = fetcher.fetch_historical_data()
    
    if full_data is None:
        logger.error("Failed to fetch data. Exiting.")
        return

    recommendations = []

    for ticker in TICKERS:
        try:
            # Extract ticker-specific data
            if len(TICKERS) > 1:
                ticker_df = full_data[ticker].dropna()
            else:
                ticker_df = full_data.dropna()
                
            if ticker_df.empty:
                continue

            # Get Signal
            action = strategy.get_action(ticker_df)
            price = ticker_df['Close'].iloc[-1]
            
            if action == 'BUY':
                units = risk_mgr.calculate_position_size(portfolio_value, price)
                recommendations.append(f"BUY {ticker}: {units} units at ${price:.2f}")
            elif action == 'SELL':
                recommendations.append(f"SELL {ticker} at ${price:.2f}")
            else:
                recommendations.append(f"HOLD {ticker} at ${price:.2f}")
                
        except Exception as e:
            logger.error(f"Error processing {ticker}: {e}")

    # Output Results
    print("\n--- AlphaGuard Daily Report ---")
    for rec in recommendations:
        print(rec)
    print("-------------------------------\n")

if __name__ == "__main__":
    run_bot()
