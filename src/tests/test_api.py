"""This module defines an exemple of test"""
import pytest
from fastapi.testclient import TestClient
from server import app
from monitor import MonitorTask
from domain.schemas.disk import GetDiskReadsResponseSchema
from domain.schemas.disk import GetDiskWritesResponseSchema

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

    def __init__(self):
        MonitorTask.__init__(self)

@pytest.fixture
def fake_client():
    """
    This fixture returns a fake client to test the API.

    Returns:
        TestClient: A FastAPI test client
    """
    with TestClient(app) as client:
        yield client


def test_health(fake_client):
    """
    Test the health endpoint of the API.

    Args:
        fake_client (TestClient): A FastAPI test client

    Returns:
        None
    """
    response = fake_client.get("/health")
    assert response.status_code == 200


def test_get_cpu_usage(fake_client):
    """
    Test the CPU usage endpoint of the API.

    Args:
        fake_client (TestClient): A FastAPI test client

    Returns:
        None
    """

    # backup of the existing monitortask to restore it after the test
    save_app = app.state.monitortask
    # use fake monitor to have deterministic values
    app.state.monitortask = MonitorTaskFake()
    response = fake_client.get("/metrics/v1/cpu/usage")
    assert response.status_code == 200
    # restore monitortask for next test
    app.state.monitortask = save_app


def test_get_ram_usage(fake_client):
    """
    This function tests the RAM usage endpoint of the API.

    Args:
        fake_client (TestClient): A FastAPI test client

    Returns:
        None
    """
    response = fake_client.get("/metrics/v1/ram/usage")
    # we can test types but not values because they will change at each test.
    assert response.status_code == 200
    assert isinstance(response.json()["usage"], float)


def test_get_disk_reads(fake_client):
    """
    This function tests the disk reads endpoint of the API.

    Args:
        fake_client (TestClient): A FastAPI test client

    Returns:
        None
    """

    response = fake_client.get("/metrics/v1/disk/reads")
    assert response.status_code == 200
    # Vérifie que la réponse est au bon format
    response_data = response.json()
    # Vérifie que la réponse correspond au schéma défini par Pydantic
    try:
        GetDiskReadsResponseSchema(**response_data)
    except Exception as e:
        assert False, f"Le format de la réponse ne correspond pas au schéma attendu. Détails: {e}"
    assert isinstance(response_data["number"], int), "Le champ 'number' doit être un entier"
    assert response_data["number"] >= 0, "Le champ 'number' doit être supérieur ou égal à 0"


def test_get_disk_writes(fake_client):
    """
    This function tests the disk writes endpoint of the API.

    Args:
        fake_client (TestClient): A FastAPI test client

    Returns:
        None
    """
    response = fake_client.get("/metrics/v1/disk/writes")
    assert response.status_code == 200
    # Vérifie que la réponse est au bon format
    response_data = response.json()
    # Vérifie que la réponse correspond au schéma défini par Pydantic
    try:
        GetDiskWritesResponseSchema(**response_data)
    except Exception as e:
        assert False, f"Le format de la réponse ne correspond pas au schéma attendu. Détails: {e}"
    assert isinstance(response_data["number"], int), "Le champ 'number' doit être un entier"
    assert response_data["number"] >= 0, "Le champ 'number' doit être supérieur ou égal à 0"


def test_get_log_usage(fake_client):
    """
    This function tests the log usage endpoint of the API.

    Args:
        fake_client (TestClient): A FastAPI test client

    Returns:
        None
    """

    response = fake_client.get("/metrics/v1/log/info")
    assert response.status_code == 200
    response_data = response.json()
    # Check the structure and types of the response
    assert isinstance(response_data["total_ip"], int)
    assert isinstance(response_data["good"], int)
    assert isinstance(response_data["error"], int)
    assert isinstance(response_data["total_pages"], dict)
    # Need to be positive
    assert response_data["total_ip"] >= 0
    assert response_data["good"] >= 0
    assert response_data["error"] >= 0