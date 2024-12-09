"""
This module defines a data transfer model for a GetRamResponseSchema.
"""
from pydantic import BaseModel

class GetRamResponseSchema(BaseModel):
    """
    RAM information.

    Attributes:
        usage (int): The RAM usage in int format.
    """

    usage: float
