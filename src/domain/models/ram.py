"""
This module defines a data model for RAM information.
"""
from pydantic import BaseModel

class Ram(BaseModel):
    """
    Representing RAM information.

    Attributes:
        usage (float): The RAM usage in float format.
    """
    
    usage: float
