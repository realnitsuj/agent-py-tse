"""
This module defines a data transfer model for a GetCpuResponseSchema.
"""
from pydantic import BaseModel


class GetDiskReadsSchema(BaseModel):
    """
    Pydantic data model for the response schema representing disk reads information.

    Attributes:
        number (int): The number of disk reads.
    """

    number: int


class GetDiskWritesSchema(BaseModel):
    """
    Pydantic data model for the response schema representing CPU core number.

    Attributes:
        number (int): The number of disk reads.
    """

    number: int
