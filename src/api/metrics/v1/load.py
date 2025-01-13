"""
This module defines API routes for handling load-related data.
"""

from fastapi import APIRouter, Request
from domain.schemas import ExceptionResponseSchema
from domain.schemas.load import GetLoadResponseSchema

load_router = APIRouter()

@load_router.get(
    "/average",
    response_model=GetLoadResponseSchema,
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_load_info(request: Request) -> GetLoadResponseSchema:
    """
    Get load information.

    Returns:
        GetLoadResponseSchema: The load information.
    """
    
    return GetLoadResponseSchema(load=request.app.state.monitortask.load)