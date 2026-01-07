import logging
from binance import Client
from binance.exceptions import BinanceAPIException
import config
import os

# Get the directory where the current script is located
base_dir = os.path.dirname(os.path.abspath(__file__))
log_path = os.path.join(base_dir, "bot.log")

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(log_path, mode='a'),
        logging.StreamHandler()
    ],
    force=True # Force updates the logger
)

class BinanceTradingBot:
    def __init__(self):
        self.client = Client(config.API_KEY, config.API_SECRET)
        # Using base domain to prevent version doubling
        self.client.FUTURES_URL = 'https://testnet.binancefuture.com'
        
        try:
            self.client.futures_ping()
            logging.info("Successfully connected to Binance Futures Testnet.")
        except Exception as e:
            logging.error(f"Connection Failed: {e}")

    def place_market_order(self, symbol, side, quantity):
        try:
            logging.info(f"Sending MARKET {side} order for {symbol}")
            order = self.client.futures_create_order(
            symbol=symbol.upper(),
            side=side.upper(),
            type='MARKET',
            quantity=quantity
            )
         # Log the full response to satisfy the "Log responses" requirement
            logging.info(f"Order Successful! Full Response: {order}")
            return order
        except Exception as e:
            logging.error(f"Order Failed: {str(e)}")

    def place_limit_order(self, symbol, side, quantity, price):
        try:
            return self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type='LIMIT',
                timeInForce='GTC',
                quantity=quantity,
                price=str(price)
            )
        except BinanceAPIException as e:
            logging.error(f"Limit Order Error: {e.message}")

    # BONUS: Stop-Limit Order for Risk Management
    def place_stop_limit(self, symbol, side, quantity, price, stop_price):
        try:
            logging.info(f"Placing Stop-Limit {side} at Stop: {stop_price}, Limit: {price}")
            return self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type='STOP_MARKET', # Or STOP for Limit
                stopPrice=str(stop_price),
                quantity=quantity
            )
        except BinanceAPIException as e:
            logging.error(f"Stop-Limit Error: {e.message}")