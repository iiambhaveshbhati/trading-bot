import logging
from pathlib import Path


LOG_FILE = Path(__file__).resolve().parent.parent / "bot.log"


class ContextFilter(logging.Filter):
    """Ensure optional request/response fields always exist on log records."""

    def filter(self, record: logging.LogRecord) -> bool:
        if not hasattr(record, "request"):
            record.request = "-"
        if not hasattr(record, "response"):
            record.response = "-"
        if not hasattr(record, "base_url"):
            record.base_url = "-"
        return True


def setup_logging() -> None:
    """Configure file logging for API requests, responses, and errors."""
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.INFO)

    for handler in list(root_logger.handlers):
        root_logger.removeHandler(handler)

    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setLevel(logging.INFO)
    file_handler.addFilter(ContextFilter())
    file_handler.setFormatter(
        logging.Formatter(
            "%(asctime)s | %(levelname)s | %(name)s | %(message)s | "
            "base_url=%(base_url)s | request=%(request)s | response=%(response)s"
            ,
            datefmt="%Y-%m-%d %H:%M:%S",
        )
    )

    root_logger.addHandler(file_handler)
