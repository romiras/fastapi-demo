import logging
import uuid

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response

from app.core.context import request_id_ctx_var

logger = logging.getLogger("app.middleware")


class TraceIdMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        request_id = request.headers.get("X-Request-ID", str(uuid.uuid4()))

        # Set ContextVar and Request State
        token = request_id_ctx_var.set(request_id)
        request.state.request_id = request_id

        try:
            response = await call_next(request)
            response.headers["X-Request-ID"] = request_id
            return response
        finally:
            request_id_ctx_var.reset(token)


class RequestLoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        try:
            response = await call_next(request)

            log_data = {
                "message": "Request processed",
                "path": request.url.path,
                "method": request.method,
                "status_code": response.status_code,
                "request_id": request_id_ctx_var.get(),
            }
            # Pass dictionary directly to logger to avoid double JSON encoding
            logger.info(log_data)

            return response
        except Exception as e:
            log_data = {
                "message": "Request failed",
                "path": request.url.path,
                "method": request.method,
                "request_id": request_id_ctx_var.get(),
                "error": str(e),
            }
            logger.error(log_data)
            raise e
