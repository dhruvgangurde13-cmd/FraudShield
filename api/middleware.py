"""Request logging middleware (NFR-LOG-001).

Single-line format: [timestamp] METHOD /path STATUS duration_ms
"""

import time
import logging
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response

log = logging.getLogger("fraudshield.access")


class RequestLoggingMiddleware(BaseHTTPMiddleware):
    """Log every request with method, path, status, and duration."""

    async def dispatch(self, request: Request, call_next) -> Response:
        start = time.time()
        response = await call_next(request)
        duration_ms = int((time.time() - start) * 1000)
        log.info(
            f"{request.method} {request.url.path} "
            f"{response.status_code} {duration_ms}ms"
        )
        return response
