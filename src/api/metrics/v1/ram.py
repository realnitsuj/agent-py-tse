"""
This module defines API routes for handling RAM-related data.
"""
from fastapi import APIRouter, Request
from domain.services.ramservice import RamService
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
    ram_service = RamService()
    usage = await ram_service.get_ram(request.app.state.monitortask)
    return GetRamResponseSchema(usage=usage)