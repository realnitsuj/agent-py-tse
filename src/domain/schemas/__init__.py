from pydantic import BaseModel
from .cpu import GetCpuResponseSchema, GetCpuCoreResponseSchema
from .ram import GetRamResponseSchema
from .disk import GetDiskReadsResponseSchema, GetDiskWritesResponseSchema, GetDiskUsageResponseSchema


class ExceptionResponseSchema(BaseModel):
    error: str


__all__ = [
    "GetCpuResponseSchema",
    "GetCpuCoreResponseSchema",
    "GetRamResponseSchema",
    "GetDiskReadsWritesResponseSchema",
    "GetDiskUsageResponseSchema",
    "ExceptionResponseSchema",
]
