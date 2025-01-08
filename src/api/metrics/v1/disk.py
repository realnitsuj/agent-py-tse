"""
This module defines API routes for handling disk-related data.
"""
from fastapi import APIRouter, Request
from domain.services.diskservice import DiskService
from domain.schemas import (
    ExceptionResponseSchema,
    GetDiskReadsResponseSchema,
    GetDiskWritesResponseSchema,
    GetDiskUsageResponseSchema,
)

disk_router = APIRouter()

@disk_router.get(
    "/reads", 
    response_model=GetDiskReadsResponseSchema,
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_disk_reads(request: Request) -> GetDiskReadsResponseSchema:
    """
    Route to get disk reads.
    """
    usage = await DiskService().get_disk(request.app.state.monitortask)
    return GetDiskReadsResponseSchema(reads=usage.reads)



@disk_router.get(
    "/writes", 
    response_model=GetDiskWritesResponseSchema,
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_disk_writes(request: Request) -> GetDiskWritesResponseSchema:
    """
    Route to get disk writes.
    """
    usage = await DiskService().get_disk(request.app.state.monitortask)
    return GetDiskWritesResponseSchema(writes=usage.writes)

@disk_router.get(
    "/usage", 
    response_model=GetDiskUsageResponseSchema,
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_disk_usage(request: Request) -> GetDiskUsageResponseSchema:
    """
    Route to get disk usage.
    """
    usage_service = await DiskService().get_disk(request.app.state.monitortask)
    return GetDiskUsageResponseSchema(usage=usage_service.usage, total=usage_service.total, percent=usage_service.percent)
