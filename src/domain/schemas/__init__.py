from pydantic import BaseModel
from .cpu import GetCpuResponseSchema, GetCpuCoreResponseSchema
from .ram import GetRamResponseSchema
from .disk import GetDiskReadsSchema, GetDiskWritesSchema


class ExceptionResponseSchema(BaseModel):
    error: str


__all__ = [
    "GetCpuResponseSchema",
    "GetCpuCoreResponseSchema",
    "GetRamResponseSchema",
    "GetDiskReadsSchema",
    "GetDiskWritesSchema",
    "ExceptionResponseSchema",
]
