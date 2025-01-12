"""
This module defines API routes for handling CPU-related data.
"""
from typing import List
from fastapi import APIRouter, Request
from domain.schemas import (
    ExceptionResponseSchema,
    GetCpuResponseSchema,
    GetCpuCoreResponseSchema,
    GetCpuNameResponseSchema,
    GetCpuFreqResponseSchema,
)
from domain.services import CpuService

cpu_router = APIRouter()


@cpu_router.get(
    "/usage",
    response_model=List[GetCpuResponseSchema],
    # response_model_exclude={"id"},
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_cpu(request: Request) -> List[GetCpuResponseSchema]:
    """
    Route to get a list of CPU data.

    Args:
        request (Request): The incoming request.

    Returns:
        List[GetCpuResponseSchema]: A list of CPU data as per the response model.
    """
    return await CpuService().get_cpu(request.app.state.monitortask)


@cpu_router.get(
    "/core",
    response_model=GetCpuCoreResponseSchema,
    # response_model_exclude={"id"},
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_core_number(request: Request) -> GetCpuCoreResponseSchema:
    """
    Route to get the number of CPU core.

    Args:
        request (Request): The incoming request.

    Returns:
        int: number of cpu core.
    """
    return GetCpuCoreResponseSchema(number=request.app.state.monitortask.num_cores)

@cpu_router.get(
    "/name",
    response_model=GetCpuNameResponseSchema,
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_cpu_name(request: Request) -> GetCpuNameResponseSchema:
    """
    Route to get the CPU name.

    Args:
        request (Request): The incoming request.

    Returns:
        name: the CPU name.
    """
    return GetCpuNameResponseSchema(name=request.app.state.monitortask.cpu_name)

@cpu_router.get(
    "/freq",
    response_model=GetCpuFreqResponseSchema,
    responses={"400": {"model": ExceptionResponseSchema}},
)
async def get_cpu_freq(request: Request) -> GetCpuFreqResponseSchema:
    """
    Route to get the current frequency of CPU.

    Args:
        request (Request): The incoming request.

    Returns:
        freq: the current CPU frequency (average of every threads).
    """
    return GetCpuFreqResponseSchema(freq=request.app.state.monitortask.cpu_freq)