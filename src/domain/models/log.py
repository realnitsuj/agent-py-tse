"""
This module contains the data model for representing Log information.

The data model is used to define the structure of the data that is returned by the API routes.
"""

from pydantic import BaseModel

# CPU data model
class Log(BaseModel):
    """
    Pydantic data model for representing Log information.

    Attributes:
        nbip (int)
        failed (int)
        succed (int)
        nbwebsites (dict)
    """
    nbip: int
    failed: int
    succeed: int
    nbwebsites: dict