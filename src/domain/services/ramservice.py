"""
This module defines a controller class for fetching CPU values from a monitoring task.
"""
import subprocess
from monitor import MonitorTask
from domain.models import Ram

# Controller class to fetch cpu values from monitoring task
class RamService:
    """
    Controller class to fetch RAM values from a monitoring task.
    """

    def __init__(self):
        ...

    async def get_ram(self,monitor_task: MonitorTask) -> int:
        """
        Get CPU values from the provided monitoring task and return them as a list of Cpu objects.

        Args:
            None

        Returns:
            ram: The free RAM.
        """

        return Ram(usage = monitor_task.ram_usage)

    def __str__(self):
        return self.__class__.__name__
