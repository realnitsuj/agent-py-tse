"""
This module defines a data transfer model for a GetLoadResponseSchema.
"""
from pydantic import BaseModel


class GetLoadResponseSchema(BaseModel):
    """
    Pydantic data model for the response schema representing system load information.

    Attributes:
        load1 (float): average load on the past minute. 
        load5 (float): average load on the past 5 minutes. 
        load15 (float): average load on the past 15 minutes. 
    """

    load: tuple[float, float, float]