"""
This module defines a data model for disk information.
"""
from pydantic import BaseModel


class Disk(BaseModel):
    """
    Pydantic data model for representing disk information.

    Attributes:
        reads (int): The reads of disk reading.
        writes (int): The writes of disk writing.
    """

    reads: int
    writes: int
    usage: float
    total: float
    percent: float
