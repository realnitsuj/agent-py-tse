"""
This module defines a controller class for fetching Process values from a monitoring task.
"""
from typing import List
from domain.models import Process
from monitor import MonitorTask


# Controller class to fetch Process values from monitoring task
class ProcessService:
    """
    Controller class to fetch Process values from a monitoring task.
    """

    def __init__(self):
        ...

    async def get_process(self, monitor_task: MonitorTask) -> List[Process]:
        """
        Get Process values from the provided monitoring task and return them as a list of Process objects.

        Args:
            monitor_task (MonitorTask): The monitoring task to fetch Process data from.

        Returns:
            List[Process]: A list of Process objects containing Process values.
        """
        processlist = []
        for core, usage in enumerate(monitor_task.process):
            processlist.append(Process(pid=pid, name=info['name'], cpu_cons=info['cpu_times'], ram_cons=info['memory_info'].rss))
        return Processlist

    def __str__(self):
        return self.__class__.__name__
