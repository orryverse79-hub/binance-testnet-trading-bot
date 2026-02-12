import logging

def place_order(client, symbol, side, order_type, quantity, price=None, stop_price=None):
    try:
        logging.info(
            f"Placing order: {symbol} {side} {order_type} qty={quantity} price={price} stop={stop_price}"
        )

        if order_type == "MARKET":
            response = client.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        elif order_type == "LIMIT":
            response = client.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=str(price),
                timeInForce="GTC"
            )

        elif order_type == "STOP_LIMIT":
            response = client.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP",
                quantity=quantity,
                price=str(price),
                stopPrice=str(stop_price),
                timeInForce="GTC"
            )

        else:
            raise ValueError("Unsupported order type")

        # Fetch updated order status
        order_id = response["orderId"]
        updated = client.client.futures_get_order(
            symbol=symbol,
            orderId=order_id
        )
        
        logging.info(f"Final Order Status: {updated}")
        return updated


    except Exception as e:
        logging.error(f"Order failed: {str(e)}")
        raise
