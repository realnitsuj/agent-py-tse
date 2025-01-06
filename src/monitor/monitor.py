"""This module defines a `MonitorTask` class for monitoring metrics on a host."""
import time
import psutil


class MonitorTask:
    """A class for monitoring metrics."""

    interval: int
    cpu_percent: list[float]
    num_cores: int
    disk_reads: int
    disk_writes: int
    ram_usage: int

    def __init__(self) -> None:
        """
        Initialize the MonitorTask class.

        Add initialization tasks here like checks
        The monitoring interval is 3 seconds.
        """
        self.interval = 3
        self.num_cores = psutil.cpu_count(logical=False)
        self.cpu_percent = [0] * self.num_cores
        self.disk_reads = 0
        self.disk_writes = 0
        self.ram_usage = 0

    def monitor(self):
        """Continuously monitor and store the result in an attribute."""
        while True:
            self.cpu_percent = psutil.cpu_percent(percpu=True)
            self.disk_reads = psutil.disk_io_counters()[0]
            self.disk_writes = psutil.disk_io_counters()[1]
            self.ram_usage = round((psutil.virtual_memory().total - psutil.virtual_memory().available) / (1024**3), 2) # pour obtenir une valeur plus proche de la mémoire totale utilisée
            time.sleep(self.interval)

    def __str__(self) -> str:
        return f"MonitorTask(interval = {self.interval})"
