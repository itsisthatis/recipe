from fastapi import Request
from fastapi.responses import JSONResponse
import logging

logger = logging.getLogger(__name__)

class NotFoundError(Exception):
    def __init__(self, detail: str): self.detail = detail

async def not_found_handler(request: Request, exc: NotFoundError):
    logger.warning("NotFound: %s %s", request.url.path, exc.detail)
    return JSONResponse(status_code=404, content={"error": exc.detail})

async def generic_handler(request: Request, exc: Exception):
    logger.exception("Unhandled error at %s", request.url.path)
    return JSONResponse(status_code=500, content={"error": "Internal server error"})