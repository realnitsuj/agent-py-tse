from fastapi import APIRouter, Request
from domain.schemas import (
    ExceptionResponseSchema,
    GetLogResponseSchema,
)
from domain.services import LogService

log_router = APIRouter()

@log_router.get(
    "/usage",
    response_model=GetLogResponseSchema,
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_log_usage(request: Request) -> GetLogResponseSchema:
    log_service = LogService()
    log_data = log_service.count_log()
    return GetLogResponseSchema(
        nbip=log_data['total_ip'],
        succeed=log_data['good'],
        failed=log_data['error'],
        nbwebsites=log_data['total_pages']
    )

