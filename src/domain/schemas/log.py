from pydantic import BaseModel

class GetLogResponseSchema(BaseModel):
    """
    Pydantic data model for representing Log information.

    Attributes:
        nbip (int)
        failed (int)
        succeed (int)
        nbwebsites (dict)
    """
    nbip: int
    failed: int
    succeed: int
    nbwebsites: dict

class GetLogUsageSchema(BaseModel):
    """
    Pydantic data model for representing Log usage information.

    Attributes:
        total_ip (int)
        good (int)
        error (int)
        total_pages (dict)
    """
    total_ip: int
    good: int
    error: int
    total_pages: dict