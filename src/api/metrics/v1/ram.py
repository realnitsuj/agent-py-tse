"""
This module defines API routes for handling RAM-related data.
"""
from fastapi import APIRouter, Request
from domain.schemas import (
    ExceptionResponseSchema,
    GetRamResponseSchema,
)

ram_router = APIRouter()

@ram_router.get(
    "/usage", 
    response_model=GetRamResponseSchema,
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_ram_usage(request: Request) -> GetRamResponseSchema:
    """
    Route to get RAM usage data.
    """    
    return GetRamResponseSchema(usage=request.app.state.monitortask.ram_usage)