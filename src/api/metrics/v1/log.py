from fastapi import APIRouter, Request
from domain.schemas import ExceptionResponseSchema
from domain.schemas.log import GetLogInfoSchema
from domain.services import LogService

log_router = APIRouter()

@log_router.get(
    "/info",
    response_model=GetLogInfoSchema,
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_log_info(request: Request) -> GetLogInfoSchema:
    log_service = LogService()
    log_data = log_service.count_log()
    return GetLogInfoSchema(
        total_ip=log_data['total_ip'],
        good=log_data['good'],
        error=log_data['error'],
        total_pages=log_data['total_pages']
    )

