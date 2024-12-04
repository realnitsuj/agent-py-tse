"""
This module defines a data model for disk information.
"""
from pydantic import BaseModel


class Disk(BaseModel):
    """
    Pydantic data model for representing disk information.

    Attributes:
        reads (int): The number of disk reading.
        writes (int): The number of disk writing.
    """

    reads: int
    writes: int
