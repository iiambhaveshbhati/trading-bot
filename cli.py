import argparse
import logging
from typing import Any

from bot.client import get_binance_client
from bot.logging_config import setup_logging
from bot.orders import submit_order
from bot.validators import OrderValidationError, validate_order_inputs


logger = logging.getLogger(__name__)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Binance Futures Testnet trading bot")
    parser.add_argument("--symbol", required=True, help="Trading pair symbol, for example BTCUSDT")
    parser.add_argument("--side", required=True, help="Order side: BUY or SELL")
    parser.add_argument("--type", required=True, dest="order_type", help="Order type: MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Order price for LIMIT orders")
    return parser


def print_order_summary(request: dict[str, Any]) -> None:
    print("Order Summary")
    print(f"Symbol: {request.get('symbol')}")
    print(f"Side: {request.get('side')}")
    print(f"Type: {request.get('type')}")
    print(f"Quantity: {request.get('quantity')}")
    if request.get("price") is not None:
        print(f"Price: {request.get('price')}")


def print_response_details(data: dict[str, Any] | None) -> None:
    print("Response Details")
    print(f"orderId: {_safe_value(data, 'orderId')}")
    print(f"status: {_safe_value(data, 'status')}")
    print(f"executedQty: {_safe_value(data, 'executedQty')}")


def _safe_value(data: dict[str, Any] | None, key: str) -> Any:
    if not data:
        return "N/A"
    return data.get(key, "N/A")


def main() -> None:
    setup_logging()
    args = build_parser().parse_args()

    try:
        validated = validate_order_inputs(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price,
        )
    except OrderValidationError as exc:
        logger.error("CLI validation failed: %s", exc)
        print("Order Summary")
        print(f"Symbol: {args.symbol}")
        print(f"Side: {args.side}")
        print(f"Type: {args.order_type}")
        print(f"Quantity: {args.quantity}")
        if args.price is not None:
            print(f"Price: {args.price}")
        print("Response Details")
        print("orderId: N/A")
        print("status: N/A")
        print("executedQty: N/A")
        print(f"Failure: {exc}")
        raise SystemExit(1)

    client = get_binance_client()
    result = submit_order(
        client=client,
        symbol=validated["symbol"],
        side=validated["side"],
        order_type=validated["type"],
        quantity=validated["quantity"],
        price=validated["price"],
    )

    print_order_summary(result.get("request", validated))
    print_response_details(result.get("data"))

    if result.get("success"):
        print("Success: order placed successfully.")
        return

    error = result.get("error") or {}
    print(f"Failure: {error.get('message', 'Unknown error.')}")
    raise SystemExit(1)


if __name__ == "__main__":
    main()
