"""
This module defines a controller class for fetching CPU values from a monitoring task.
"""
from domain.models import Ram
import subprocess

# Controller class to fetch cpu values from monitoring task
class RamService:
    """
    Controller class to fetch RAM values from a monitoring task.
    """

    def __init__(self):
        ...

    async def get_ram(self) -> Ram:
        """
        Get CPU values from the provided monitoring task and return them as a list of Cpu objects.

        Args:
            None

        Returns:
            ram: The free RAM.
        """
        command = "free -h | grep Mem | tr -s ' ' | cut -d' ' -f4"
        ram = subprocess.getoutput(command)

        return ram

    def __str__(self):
        return self.__class__.__name__
