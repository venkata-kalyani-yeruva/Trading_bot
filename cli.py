import click
print("CLI STARTED")
from Bot.client import get_client
from Bot.orders import place_order

@click.command()
@click.option('--symbol', required=True)
@click.option('--side', required=True)
@click.option('--order_type', required=True)
@click.option('--quantity', required=True, type=float)
@click.option('--price', required=False, type=float)

def main(symbol, side, order_type, quantity, price):

    try:
        client = get_client()

        order = place_order(
            client,
            symbol,
            side,
            order_type,
            quantity,
            price
        )

        print("ORDER SUCCESS")
        print(order)

    except Exception as e:
        print("ERROR:")
        print(e)

if __name__ == "__main__":
    main()