"""
This module defines a data model for process information.
"""
from pydantic import BaseModel


# Process data model
class Process(BaseModel):
    """
    Pydantic data model for representing process information.

    Attributes:
        pid (int): The PID of the process.
        name (str): The name of the process.
        cpu_cons (float): The CPU consumption of the process.
        ram_cons (float): The RAM consumption of the process.
    """

    pid: int
    name: str
    cpu_cons: float
    ram_cons: float