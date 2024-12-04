from pydantic import BaseModel
from .cpu import GetCpuResponseSchema, GetCpuCoreResponseSchema
from .ram import GetRamResponseSchema
from .disk import GetDiskReadsResponseSchema, GetDiskWritesResponseSchema


class ExceptionResponseSchema(BaseModel):
    error: str


__all__ = [
    "GetCpuResponseSchema",
    "GetCpuCoreResponseSchema",
    "GetRamResponseSchema",
    "GetDiskReadsResponseSchema",
    "GetDiskWritesResponseSchema",
    "ExceptionResponseSchema",
]
