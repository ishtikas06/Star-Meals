import json
from fastapi import Request
from fastapi.responses import JSONResponse, Response
from starlette.middleware.base import BaseHTTPMiddleware
from src.schema.response import ModelResponse, ErrorResponse

EXCLUDED_PATHS = ("/docs", "/redoc", "/openapi.json")

class ResponseMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request: Request, call_next):

        if any(request.url.path.startswith(p) for p in EXCLUDED_PATHS):
            return await call_next(request)

        response: Response = await call_next(request)

        body = b"".join([chunk async for chunk in response.body_iterator])
        response.body_iterator = iter([body])

        try:
            data = json.loads(body)
        except Exception:
            data = body.decode(errors="ignore")

        if isinstance(data, dict) and "data" in data and "error" in data:
            return response

        if response.status_code < 400:
            result = ModelResponse(data=data, error=None)

        else:
            result = ModelResponse(data=None,
                                   error=ErrorResponse(message=data,
                                   status_code=response.status_code))

        return JSONResponse(
            content=result.model_dump(),
            status_code=response.status_code
        )
