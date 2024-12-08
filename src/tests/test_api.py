"""This module defines an exemple of test"""
import threading
from fastapi.testclient import TestClient
from server import app
from monitor import MonitorTask
from src.domain.services.logservice import log_parser, count_log


class MonitorTaskFake(MonitorTask):
    """
    Monitor class to mock the real monitor
    Instead of using the real monitor that fetch data on the host
    we use a monitor that provide "fake" values to control the output
    and make deterministic test (deterministic = repeatable and known values)
    """
    interval: int = 0
    cpu_percent: list[float] = ["10", "12"]
    num_cores: int = 3

    def monitor(self):
        pass

# Launching the real monitor for test involving the real monitor
client = TestClient(app)
thread = threading.Thread(target=app.state.monitortask.monitor, daemon=True)
thread.start()


def test_health():
    response = client.get("/health")
    assert response.status_code == 200


def test_get_cpu_usage():
    # backup of the existing monitortask to restore it after the test
    save_app = app.state.monitortask
    # use fake monitor to have deterministic values
    app.state.monitortask = MonitorTaskFake()
    response = client.get("/metrics/v1/cpu/usage")
    assert response.status_code == 200
    assert response.json() == [{"id": 0, "usage": "10"}, {"id": 1, "usage": "12"}]
    # restore monitortask for next test
    app.state.monitortask = save_app


def test_get_cpu_core():
    response = client.get("/metrics/v1/cpu/core")
    # we can test types but not values because they will change at each test.
    assert response.status_code == 200
    assert isinstance(response.json()["number"], int)

# Exemple de ligne de log
LOG = (
    'localhost:80 192.168.240.50 - - [08/Dec/2024:10:55:20 +0000] "GET / HTTP/1.0" '
    '200 15075 "-" "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 '
    '(KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36"'
)

result_log = ['192.168.240.50','[08/Dec/2024:10:55:20 +0000]','GET', '/ HTTP/1.0','200']
page = {"Home":2, "Welcome to Wordpress":1, "Sample Page":1 }

def test_parsing():
    """
    Test case for parsing a log using `log_parser`.

    This function tests the `log_parser` function by passing a log message
    (`LOG`) and checks if the returned result matches the `result_log`.

    Raises:
        AssertionError: If the parsed result does not match the expected result.
    """
    result = log_parser(LOG)
    print(result)
    print(result_log)
    assert result == result_log

def test_count_log() :
    """
    Test case for counting logs in a file.

    This function tests the `count_log` function by providing a file path
    and asserts the counts of unique IPs, successful requests, failed requests,
    and page visit counts against expected values.

    Raises:
        AssertionError: If the counts of IPs, successful requests, failed requests,
                        or page visits do not match the expected values.
    """
    result = count_log("src/tests/filelog.txt")
    assert result['total_ip'] == 3
    assert result['good'] == 3
    assert result['error'] == 1
    assert result['total_pages'] == page
