from fastapi import APIRouter, Request
from domain.schemas import (
    ExceptionResponseSchema,
    GetLogResponseSchema,
)
from domain.services import LogService

log_router = APIRouter()