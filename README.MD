# Binance Futures Testnet Trading Bot

A Python-based CLI tool to interact with the Binance USDT-M Futures Testnet.

## Implementation Details
- **Connectivity:** Uses `python-binance` with manual base URL configuration to ensure stability on the Testnet.
- **Order Types:** Supports Market, Limit, and Stop-Market orders.
- **Logging:** All API interactions and system states are logged to `bot.log`.
- **Validation:** Implements CLI input validation for trading sides and numerical quantities.

## How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Configure `.env` with `BINANCE_API_KEY` and `BINANCE_API_SECRET`.
3. Run the bot: `python bot.py`