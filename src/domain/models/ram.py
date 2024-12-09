"""
This module defines a data model for RAM information.
"""
from pydantic import BaseModel

class Ram(BaseModel):
    """
    Representing RAM information.

    Attributes:
        usage (int): The RAM usage in int format.
    """
    
    usage: float
