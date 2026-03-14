# bot/orders.py
# bot/orders.py
from bot.client import get_client
from bot.logging_config import setup_logger
# from .client import get_client
# from .logging_config import setup_logger

logger = setup_logger()
client = get_client()

def place_market_order(symbol, side, quantity):
    try:
        logger.info(f"Placing MARKET order {side} {quantity} {symbol}")
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )
        logger.info(f"Order response: {order}")
        return order
    except Exception as e:
        logger.error(f"Error placing market order: {str(e)}")
        raise

def place_limit_order(symbol, side, quantity, price):
    try:
        logger.info(f"Placing LIMIT order {side} {quantity} {symbol} at {price}")
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )
        logger.info(f"Order response: {order}")
        return order
    except Exception as e:
        logger.error(f"Error placing limit order: {str(e)}")
        raise