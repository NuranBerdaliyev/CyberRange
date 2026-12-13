import logging
import time

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from .errors import HTTP_STATUS, ApiError, ErrorCode
from .logging_setup import setup_logging
from .routes import router
from .settings import Settings

log = logging.getLogger("api")


def error_response(code: ErrorCode) -> JSONResponse:
    return JSONResponse({"code": code.value}, status_code=HTTP_STATUS[code])


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or Settings.from_env()
    setup_logging(settings.log_level)
    app = FastAPI(title="KBTU Cyber Range API", version="0.1.0")
    app.state.settings = settings

    @app.middleware("http")
    async def access_log(request: Request, call_next):
        started = time.perf_counter()
        response = await call_next(request)
        # Тело и заголовки запроса не логируются.
        log.info("request", extra={"data": {
            "method": request.method,
            "path": request.url.path,
            "status": response.status_code,
            "ms": round((time.perf_counter() - started) * 1000, 1),
        }})
        return response

    @app.exception_handler(ApiError)
    async def on_api_error(request: Request, exc: ApiError):
        return error_response(exc.code)

    @app.exception_handler(RequestValidationError)
    async def on_validation(request: Request, exc: RequestValidationError):
        # Стандартный ответ FastAPI возвращает входные данные, включая пароль.
        return error_response(ErrorCode.VALIDATION)

    app.include_router(router)
    return app


app = create_app()
