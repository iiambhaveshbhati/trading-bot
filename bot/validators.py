from typing import Any


VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT"}


class OrderValidationError(ValueError):
    """Base exception for invalid order input."""


class InvalidSymbolError(OrderValidationError):
    """Raised when the symbol is missing or malformed."""


class InvalidSideError(OrderValidationError):
    """Raised when the order side is not supported."""


class InvalidOrderTypeError(OrderValidationError):
    """Raised when the order type is not supported."""


class InvalidQuantityError(OrderValidationError):
    """Raised when the quantity is not greater than zero."""


class InvalidPriceError(OrderValidationError):
    """Raised when the price rules for the order type are violated."""


def validate_order_inputs(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float | None = None,
) -> dict[str, Any]:
    """Validate and normalize an order request."""
    normalized_symbol = _validate_symbol(symbol)
    normalized_side = _validate_side(side)
    normalized_type = _validate_order_type(order_type)
    normalized_quantity = _validate_quantity(quantity)
    normalized_price = _validate_price(normalized_type, price)

    return {
        "symbol": normalized_symbol,
        "side": normalized_side,
        "type": normalized_type,
        "quantity": normalized_quantity,
        "price": normalized_price,
    }


def _validate_symbol(symbol: str) -> str:
    if not isinstance(symbol, str) or not symbol.strip():
        raise InvalidSymbolError("Symbol is required and must be a non-empty string.")

    normalized_symbol = symbol.strip().upper()
    if normalized_symbol != symbol.strip():
        raise InvalidSymbolError("Symbol must be uppercase.")

    return normalized_symbol


def _validate_side(side: str) -> str:
    if not isinstance(side, str) or not side.strip():
        raise InvalidSideError("Side is required.")

    normalized_side = side.strip().upper()
    if normalized_side not in VALID_SIDES:
        raise InvalidSideError(f"Side must be one of: {', '.join(sorted(VALID_SIDES))}.")

    return normalized_side


def _validate_order_type(order_type: str) -> str:
    if not isinstance(order_type, str) or not order_type.strip():
        raise InvalidOrderTypeError("Type is required.")

    normalized_type = order_type.strip().upper()
    if normalized_type not in VALID_ORDER_TYPES:
        raise InvalidOrderTypeError(
            f"Type must be one of: {', '.join(sorted(VALID_ORDER_TYPES))}."
        )

    return normalized_type


def _validate_quantity(quantity: float) -> float:
    if quantity <= 0:
        raise InvalidQuantityError("Quantity must be greater than zero.")

    return quantity


def _validate_price(order_type: str, price: float | None) -> float | None:
    if order_type == "MARKET":
        if price is not None:
            raise InvalidPriceError("Price must not be provided for MARKET orders.")
        return None

    if price is None:
        raise InvalidPriceError("Price is required for LIMIT orders.")
    if price <= 0:
        raise InvalidPriceError("Price must be greater than zero.")

    return price
