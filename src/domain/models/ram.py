"""
This module defines a data model for RAM information.
"""
from pydantic import BaseModel

class Ram(BaseModel):
    """
    Representing RAM information.

    Attributes:
        usage (str): The RAM usage in string format.
    """

    usage: float
