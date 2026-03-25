from typing import Any

from .validators import OrderValidationError, validate_order_inputs


def submit_order(
    client: Any,
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float | None = None,
) -> dict[str, Any]:
    """Validate an order request and route it to the proper client method."""
    request = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity,
        "price": price,
    }

    try:
        validated = validate_order_inputs(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
        )

        if validated["type"] == "MARKET":
            return client.place_market_order(
                symbol=validated["symbol"],
                side=validated["side"],
                quantity=validated["quantity"],
            )

        return client.place_limit_order(
            symbol=validated["symbol"],
            side=validated["side"],
            quantity=validated["quantity"],
            price=validated["price"],
        )
    except OrderValidationError as exc:
        return {
            "success": False,
            "request": request,
            "data": None,
            "error": {
                "type": exc.__class__.__name__,
                "code": None,
                "message": str(exc),
            },
        }
    except Exception as exc:
        return {
            "success": False,
            "request": request,
            "data": None,
            "error": {
                "type": exc.__class__.__name__,
                "code": None,
                "message": str(exc),
            },
        }


def create_market_order(
    client: Any,
    symbol: str,
    side: str,
    quantity: float,
) -> dict[str, Any]:
    """Backward-compatible helper for market orders."""
    return submit_order(
        client=client,
        symbol=symbol,
        side=side,
        order_type="MARKET",
        quantity=quantity,
    )
