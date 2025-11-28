from pydantic import BaseModel
from typing import Any, Optional

class ErrorResponse(BaseModel):
    status_code: Optional[int] = None
    message: str
    detail: Optional[Any] = None

class ModelResponse(BaseModel):
    data: Optional[Any] = None
    error: Optional[ErrorResponse] = None
