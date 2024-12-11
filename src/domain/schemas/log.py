from pydantic import BaseModel

class GetLogInfoSchema(BaseModel):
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