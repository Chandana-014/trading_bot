import click

from bot.orders import place_order
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity
)

from bot.logging_config import setup_logger

setup_logger()

@click.command()
@click.option("--symbol", required=True)
@click.option("--side", required=True)
@click.option("--order_type", required=True)
@click.option("--quantity", required=True)
@click.option("--price", required=False)

def main(
    symbol,
    side,
    order_type,
    quantity,
    price
):

    try:

        side = validate_side(side)
        order_type = validate_order_type(order_type)
        quantity = validate_quantity(quantity)

        if order_type == "LIMIT" and not price:
            raise ValueError(
                "Price is required for LIMIT orders"
            )

        print("\nOrder Request Summary")
        print("----------------------")
        print("Symbol:", symbol)
        print("Side:", side)
        print("Type:", order_type)
        print("Quantity:", quantity)

        if price:
            print("Price:", price)

        response = place_order(
            symbol,
            side,
            order_type,
            quantity,
            price
        )

        print("\nSUCCESS")
        print("Order ID:", response.get("orderId"))
        print("Status:", response.get("status"))
        print("Executed Qty:", response.get("executedQty"))

    except Exception as e:

        print("\nFAILED")
        print(str(e))

if __name__ == "__main__":
    main()