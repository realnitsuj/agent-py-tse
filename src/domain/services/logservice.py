"""
This module contains the LogService class which is responsible for reading the log file and counting the number of unique IPs,
the number of 404 and 200 status codes, and the number of visits to each page.

The LogService class uses the apache_log_parser library to parse the log file and extract the required information.
"""

from typing import Dict, Any
import apache_log_parser

log_format = '%v %h %l %u %t \"%r\" %>s %b \"%{Referer}i\" \"%{User-Agent}i\"'
parser = apache_log_parser.make_parser(log_format)

class LogService:
    """
    LogService class is responsible for reading the log file and counting the number of unique IPs,
    the number of 404 and 200 status codes, and the number of visits to each page.
    """
    def __init__(self):
        self.log_file = "src/tests/access.log"

    def count_log(self) -> Dict[str, Any]:
        """
        Count the number of unique IPs, the number of 404 and 200 status codes, and the number of visits to each page.

        Returns:
            Dict[str, Any]: A dictionary containing the log information.
        """
        unique_ips = set()
        page_visits = {}
        cpt_404 = 0
        cpt_200 = 0

        try:
            with open(self.log_file, 'r', encoding="utf-8") as file:
                for line in file:
                    try:
                        log_data = parser(line)
                        ip = log_data['remote_host']
                        status = log_data['status']
                        request_url = log_data.get('request_url_path', '/')  # Get path or default to '/'

                        unique_ips.add(ip)
                        if status == '404':
                            cpt_404 += 1
                        elif status == '200':
                            cpt_200 += 1

                        if request_url in page_visits:
                            page_visits[request_url] += 1
                        else:
                            page_visits[request_url] = 1
                    except apache_log_parser.LineDoesntMatchException:
                        continue  # Skip malformed lines

            return {
                'total_ip': len(unique_ips),
                'good': cpt_200,
                'error': cpt_404,
                'total_pages': page_visits
            }

        except FileNotFoundError:
            return {'total_ip': 0, 'good': 0, 'error': 0, 'total_pages': {}}