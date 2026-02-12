import argparse
from bot.client import BinanceClient
from bot.orders import place_order
from bot.validators import *
from bot.logging_config import setup_logging

API_KEY = "JdUAAxJr8U8kKyYeJMziKswheq6CvFiIW52t5q1JmPtwaeUcFum2bfwCHOZcBrai"
API_SECRET = "xBfsUnWcFrN81jdp4KC6W65faS4Ecr6McoJVeBGv6yjcbmkB5DiAd0A7rKHZpouo"

def main():
    setup_logging()

    parser = argparse.ArgumentParser()
    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float)
    parser.add_argument("--stop_price", type=float)

    args = parser.parse_args()

    try:
        validate_side(args.side)
        validate_order_type(args.type)
        validate_quantity(args.quantity)
        validate_price(args.price, args.type)
        validate_stop_price(args.stop_price, args.type)

        client = BinanceClient(API_KEY, API_SECRET)

        response = place_order(
            client,
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price,
            args.stop_price
        )

        print("\nOrder Summary:")
        print(f"Symbol: {args.symbol}")
        print(f"Side: {args.side}")
        print(f"Type: {args.type}")
        print(f"Quantity: {args.quantity}")
        
        print("\nOrder Response:")
        print(f"Order ID: {response.get('orderId')}")
        print(f"Status: {response.get('status')}")
        print(f"Executed Qty: {response.get('executedQty')}")
        print(f"Avg Price: {response.get('avgPrice')}")
        
        print("\nOrder placed successfully.")



    except Exception as e:
        print(f"Error: {str(e)}")

if __name__ == "__main__":
    main()
