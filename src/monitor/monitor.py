"""This module defines a `MonitorTask` class for monitoring metrics on a host."""
import time
import psutil
from psutil._common import bytes2human
import platform

class MonitorTask:
    """A class for monitoring metrics."""

    interval: int
    cpu_percent: list[float]
    num_cores: int
    cpu_name: str
    cpu_freq: float
    disk_reads: int
    disk_writes: int
    disk_usage: int
    disk_total: int
    disk_percent: float
    ram_usage: int
    process: list[tuple[int, str, float, float]]
    load: tuple[float, float, float]

    def __init__(self) -> None:
        """
        Initialize the MonitorTask class.

        Add initialization tasks here like checks
        The monitoring interval is 3 seconds.
        """
        self.interval = 3
        self.num_cores = psutil.cpu_count(logical=False)
        self.cpu_percent = [0] * self.num_cores
        self.cpu_name = platform.processor()
        self.cpu_freq = 0
        self.disk_reads = 0
        self.disk_writes = 0
        self.disk_usage = 0
        self.disk_total = 0
        self.disk_percent = 0
        self.ram_usage = 0
        self.load = (0, 0, 0)
        self.process = [(0, "", 0, 0)]

    def monitor(self):
        """Continuously monitor and store the result in an attribute."""
        while True:
            self.cpu_percent = psutil.cpu_percent(percpu=True)
            self.cpu_freq = psutil.cpu_freq().current
            self.disk_reads = psutil.disk_io_counters()[0]
            self.disk_writes = psutil.disk_io_counters()[1]
            self.disk_usage = bytes2human(psutil.disk_usage("/").used)[:-1]
            self.disk_total = bytes2human(psutil.disk_usage("/").total)[:-1]
            self.disk_percent = psutil.disk_usage("/").percent
            self.ram_usage = round((psutil.virtual_memory().total - psutil.virtual_memory().available) / (1024**3), 2) # pour obtenir une valeur plus proche de la mémoire totale utilisée
            self.load = psutil.getloadavg()
            self.process = []
            for p in psutil.process_iter(['name', 'cpu_times', 'memory_info']):
                
                if p.info['cpu_times'] and p.info['memory_info']:
                    self.process.append((p.pid, p.info['name'], sum(p.info['cpu_times']), p.info['memory_info'].rss))
            self.process.sort(key=lambda p: (p[2], p[3]), reverse=True)
            time.sleep(self.interval)

    def __str__(self) -> str:
        return f"MonitorTask(interval = {self.interval})"
