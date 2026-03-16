import logging

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.api.routes.analyze import router as analyze_router
from app.api.routes.health import router as health_router
from app.core.exceptions import (
    DocumentTooLongError,
    LLMConnectionError,
    LLMResponseFormatError,
)
from app.core.logging import setup_logging

setup_logging()
logger = logging.getLogger(__name__)

app = FastAPI(
    title="FastAPI Document Insight API",
    version="0.1.0",
    description="API for professional document analysis with LLM integration.",
)

app.include_router(health_router)
app.include_router(analyze_router)


@app.exception_handler(DocumentTooLongError)
async def document_too_long_handler(
    request: Request, exc: DocumentTooLongError
) -> JSONResponse:
    return JSONResponse(
        status_code=400,
        content={"detail": str(exc)},
    )


@app.exception_handler(LLMConnectionError)
async def llm_connection_error_handler(
    request: Request, exc: LLMConnectionError
) -> JSONResponse:
    return JSONResponse(
        status_code=502,
        content={"detail": str(exc)},
    )


@app.exception_handler(LLMResponseFormatError)
async def llm_response_format_error_handler(
    request: Request, exc: LLMResponseFormatError
) -> JSONResponse:
    return JSONResponse(
        status_code=500,
        content={"detail": str(exc)},
    )