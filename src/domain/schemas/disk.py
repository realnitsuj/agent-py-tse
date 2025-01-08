"""
This module defines a data transfer model for a GetCpuResponseSchema.
"""
from pydantic import BaseModel


class GetDiskReadsResponseSchema(BaseModel):
    """
    Pydantic data model for the response schema representing disk reads information.

    Attributes:
        reads (int): The number of disk reads.
    """

    reads: int


class GetDiskWritesResponseSchema(BaseModel):
    """
    Pydantic data model for the response schema representing CPU core number.

    Attributes:
        writes (int): The number of disk reads.
    """

    writes: int

class GetDiskUsageResponseSchema(BaseModel):
    """
    Pydantic data model for the response schema representing disk usage informations.

    Attributes:
        usage (int): The number of bytes used.
        total (int): The number of total bytes.
        percent (float): The percent of disk used.
    """

    usage: float
    total: float
    percent: float