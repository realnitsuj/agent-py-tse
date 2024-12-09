"""
This module defines a data transfer model for a GetRamResponseSchema.
"""
from pydantic import BaseModel

class GetRamResponseSchema(BaseModel):
    """
    RAM information.

    Attributes:
        usage (str): The RAM usage in string format.
    """

    usage: float
