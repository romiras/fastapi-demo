import json
import logging
import sys
from typing import Any

from app.core.config import get_settings
from app.core.context import request_id_ctx_var


class JsonFormatter(logging.Formatter):
    """
    Formatter that outputs JSON strings after parsing the LogRecord.
    """

    def format(self, record: logging.LogRecord) -> str:
        log_record: dict[str, Any] = {
            "level": record.levelname,
            "time": self.formatTime(record, self.datefmt),
            "name": record.name,
        }
        
        if isinstance(record.msg, dict):
            log_record.update(record.msg)
        else:
            log_record["message"] = record.getMessage()

        if record.exc_info:
            log_record["exception"] = self.formatException(record.exc_info)

        # Inject Request ID if available
        req_id = request_id_ctx_var.get()
        if req_id:
            log_record["request_id"] = req_id

        return json.dumps(log_record)


def setup_logging() -> None:
    """
    Configure the root logger to use JsonFormatter.
    """
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(JsonFormatter())
    # force=True ensures we override any existing configuration (e.g. from Uvicorn default)
    logging.basicConfig(level=logging.INFO, handlers=[handler], force=True)

    # Silence Uvicorn's standard access log since we use a custom middleware
    logging.getLogger("uvicorn.access").setLevel(logging.WARNING)

    # Configure SQLAlchemy logging
    # We want SQL logs only if DEBUG is True.
    # SQLAlchemy logs SQL queries at INFO level.
    settings = get_settings()
    sqlalchemy_logger = logging.getLogger("sqlalchemy.engine")
    if settings.DEBUG:
        sqlalchemy_logger.setLevel(logging.INFO)
    else:
        sqlalchemy_logger.setLevel(logging.WARNING)
