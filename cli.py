# cli.py
# cli.py (add at the very top)
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import argparse
from bot.orders import place_market_order, place_limit_order
from bot.validators import *

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        validate_symbol(args.symbol)
        validate_side(args.side)
        validate_order_type(args.type)
        validate_quantity(args.quantity)
        validate_price(args.price, args.type)

        print("\n===== ORDER REQUEST =====")
        print(f"Symbol: {args.symbol}")
        print(f"Side: {args.side}")
        print(f"Type: {args.type}")
        print(f"Quantity: {args.quantity}")
        print(f"Price: {args.price}")

        if args.type == "MARKET":
            order = place_market_order(args.symbol, args.side, args.quantity)
        else:
            order = place_limit_order(args.symbol, args.side, args.quantity, args.price)

        print("\n===== ORDER RESPONSE =====")
        print("Order ID:", order["orderId"])
        print("Status:", order["status"])
        print("Executed Qty:", order["executedQty"])
        if "avgPrice" in order:
            print("Avg Price:", order["avgPrice"])
        print("\nOrder executed successfully")

    except Exception as e:
        print("\nError:", str(e))

if __name__ == "__main__":
    main()