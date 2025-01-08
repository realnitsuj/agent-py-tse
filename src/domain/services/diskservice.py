"""
This module defines a controller class for fetching CPU values from a monitoring task.
"""
from domain.models import Disk
from monitor import MonitorTask


# Controller class to fetch cpu values from monitoring task
class DiskService:
    """
    Controller class to fetch disk R/W values from a monitoring task.
    """

    def __init__(self):
        ...

    async def get_disk(self, monitor_task: MonitorTask) -> Disk:
        """
        Get disk values from the provided monitoring task.

        Args:
            monitor_task (MonitorTask): The monitoring task to fetch disk data from.

        Returns:
            Disk: A Disk object containing disk values.
        """
        return Disk(reads=monitor_task.disk_reads, writes=monitor_task.disk_writes, usage=monitor_task.disk_usage, total=monitor_task.disk_total, percent=monitor_task.disk_percent)

    def __str__(self):
        return self.__class__.__name__
