"""
This module defines a data transfer model for a GetCpuResponseSchema.
"""
from pydantic import BaseModel


class GetDiskReadsResponseSchema(BaseModel):
    """
    Pydantic data model for the response schema representing disk reads information.

    Attributes:
        number (int): The number of disk reads.
    """

    number: int


class GetDiskWritesResponseSchema(BaseModel):
    """
    Pydantic data model for the response schema representing CPU core number.

    Attributes:
        number (int): The number of disk reads.
    """

    number: int
