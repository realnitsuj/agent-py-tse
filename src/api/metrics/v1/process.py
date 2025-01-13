"""
This module defines API routes for handling process-related data.
"""
from typing import List
from fastapi import APIRouter, Request
from domain.services.processservice import ProcessService
from domain.schemas import (
    ExceptionResponseSchema,
    GetProcessResponseSchema,
)

process_router = APIRouter()

@process_router.get(
    "/all", 
    response_model=List[GetProcessResponseSchema],
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_process(request: Request) -> List[GetProcessResponseSchema]:
    """
    Route to get process.
    """    
    
    return await ProcessService().get_process(request.app.state.monitortask)