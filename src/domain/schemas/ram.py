"""
This module defines a data transfer model for a GetRamResponseSchema.
"""
from pydantic import BaseModel

class GetRamResponseSchema(BaseModel):
    """
    RAM information.

    Attributes:
        usage (float): The RAM usage in float format.
    """

    usage: float
