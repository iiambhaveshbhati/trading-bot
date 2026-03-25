import logging
import os
from typing import Any

from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException
from dotenv import load_dotenv


logger = logging.getLogger(__name__)


class BinanceFuturesTestnetClient:
    """Small wrapper around python-binance for Binance Futures Testnet orders."""

    DEFAULT_BASE_URL = "https://testnet.binancefuture.com"

    def __init__(self) -> None:
        load_dotenv()

        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_SECRET_KEY") or os.getenv("BINANCE_API_SECRET")
        base_url = os.getenv("BASE_URL", self.DEFAULT_BASE_URL).rstrip("/")

        if not api_key or not api_secret:
            raise ValueError(
                "Missing BINANCE_API_KEY or BINANCE_SECRET_KEY in environment."
            )

        self.client = Client(api_key, api_secret, testnet=True, ping=False)
        self.base_url = base_url
        self.client.FUTURES_URL = f"{self.base_url}/fapi"

        logger.info(
            "Initialized Binance Futures Testnet client",
            extra={"base_url": self.client.FUTURES_URL},
        )

    def place_market_order(self, symbol: str, side: str, quantity: float) -> dict[str, Any]:
        payload = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": "MARKET",
            "quantity": quantity,
        }
        return self._submit_order(payload)

    def place_limit_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        price: float,
    ) -> dict[str, Any]:
        payload = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": "LIMIT",
            "timeInForce": "GTC",
            "quantity": quantity,
            "price": price,
        }
        return self._submit_order(payload)

    def _submit_order(self, payload: dict[str, Any]) -> dict[str, Any]:
        logger.info("Submitting futures order", extra={"request": payload})

        try:
            response = self.client.futures_create_order(**payload)
            structured_response = {
                "success": True,
                "request": payload,
                "data": response,
                "error": None,
            }
            logger.info("Futures order response received", extra={"response": response})
            return structured_response
        except (BinanceAPIException, BinanceOrderException) as exc:
            structured_response = {
                "success": False,
                "request": payload,
                "data": None,
                "error": {
                    "type": exc.__class__.__name__,
                    "code": getattr(exc, "code", None),
                    "message": str(exc),
                },
            }
            logger.exception(
                "Binance rejected futures order",
                extra={"request": payload, "response": structured_response},
            )
            return structured_response
        except Exception as exc:
            structured_response = {
                "success": False,
                "request": payload,
                "data": None,
                "error": {
                    "type": exc.__class__.__name__,
                    "code": None,
                    "message": str(exc),
                },
            }
            logger.exception(
                "Unexpected error while submitting futures order",
                extra={"request": payload, "response": structured_response},
            )
            return structured_response


def get_binance_client() -> BinanceFuturesTestnetClient:
    """Backward-compatible helper for the rest of the scaffold."""
    return BinanceFuturesTestnetClient()
