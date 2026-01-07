from basic_bot import BinanceTradingBot
import sys

def main():
    print("\n" + "="*40)
    print("--- BINANCE FUTURES TESTNET BOT ---")
    print("="*40)
    bot = BinanceTradingBot()

    try:
        symbol = input("Enter symbol (BTCUSDT): ").upper().strip()
        side = input("Enter side (BUY/SELL): ").upper().strip()
        
        # Validation
        if side not in ['BUY', 'SELL']:
            print("❌ Error: Side must be BUY or SELL.")
            return

        print("\nOrder Types: 1. MARKET | 2. LIMIT | 3. STOP-MARKET")
        choice = input("Select (1-3): ")

        quantity = float(input("Enter quantity: "))

        if choice == '1':
            res = bot.place_market_order(symbol, side, quantity)
        elif choice == '2':
            price = float(input("Enter limit price: "))
            res = bot.place_limit_order(symbol, side, quantity, price)
        elif choice == '3':
            stop_p = float(input("Enter stop price: "))
            res = bot.place_stop_limit(symbol, side, quantity, 0, stop_p) # Market Stop
        else:
            print("❌ Invalid Choice.")
            return

        print(f"\n✅ Order Processed. Check bot.log for full response details.")

    except ValueError:
        print("❌ Error: Quantity and Price must be numbers.")
    except KeyboardInterrupt:
        print("\nExiting...")
        sys.exit()

if __name__ == "__main__":
    main()
    