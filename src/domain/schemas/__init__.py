from pydantic import BaseModel
from .cpu import GetCpuResponseSchema, GetCpuCoreResponseSchema, GetCpuNameResponseSchema, GetCpuFreqResponseSchema
from .ram import GetRamResponseSchema
from .disk import GetDiskReadsResponseSchema, GetDiskWritesResponseSchema, GetDiskUsageResponseSchema
from .process import GetProcessResponseSchema

class ExceptionResponseSchema(BaseModel):
    error: str


__all__ = [
    "GetCpuResponseSchema",
    "GetCpuCoreResponseSchema",
    "GetCpuNameResponseSchema",
    "GetCpuFreqResponseSchema",
    "GetRamResponseSchema",
    "GetDiskReadsWritesResponseSchema",
    "GetDiskUsageResponseSchema",
    "GetProcessResponseSchema",
    "ExceptionResponseSchema",
]
