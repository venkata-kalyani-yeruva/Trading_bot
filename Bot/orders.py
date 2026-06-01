from binance.enums import *
from Bot.validators import validate_order

def place_order(client, symbol, side, order_type, quantity, price=None):

    validate_order(order_type, price)

    if order_type == "MARKET":

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type=ORDER_TYPE_MARKET,
            quantity=quantity
        )

    elif order_type == "LIMIT":

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type=ORDER_TYPE_LIMIT,
            timeInForce=TIME_IN_FORCE_GTC,
            quantity=quantity,
            price=price
        )

    return order