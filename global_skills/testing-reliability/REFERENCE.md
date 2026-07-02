# Testing Reliability (Reference)

## The Concept
Testing highly modular systems requires avoiding excessive internal mocking. Heavy mocking of internal repositories or domain behaviors nullifies the test—it verifies expectations, not reality.

Test the core domain logic in total isolation from the external infrastructure, while subsequently validating that modules communicate flawlessly via their public interfaces. Supply mock implementations or "Fake" in-memory versions of the Output Adapters (the Ports).

## Code Examples

### The Bad Way: Mocking the System Under Test
```python
# --- BAD WAY ---
# tests/test_payroll.py
def test_payroll_service_calculation(mocker):
    # BAD RULE VIOLATION: Mocking the internal business logic instead of the boundary
    mock_calculator = mocker.patch("src.core_accounting.domain.calculator.PayrollCalculator.calculate_gross_pay")
    mock_calculator.return_value = 1500.0
    
    result = execute_payroll_run(employee_id="E-999", hours=40, rate=25)
    
    # Proves nothing about the actual business logic
    assert result == 1500.0 
```

### The Good Way: In-Memory Fakes and FastAPI Dependency Overrides
```python
# --- GOOD WAY ---
# tests/test_timesheets.py
import pytest
from fastapi.testclient import TestClient
from src.main import app
from src.core_timesheets.domain.models import NormalizedTimesheet
from src.core_timesheets.domain.ports.repository_port import TimesheetRepositoryPort
from src.core_timesheets.application.service import TimesheetApplicationService
from src.api.dependencies import get_timesheet_service

# 1. Provide an In-Memory Fake Adapter
class InMemoryTimesheetRepository(TimesheetRepositoryPort):
    def __init__(self):
        self.database = []
    def save_timesheet(self, timesheet: NormalizedTimesheet) -> None:
        self.database.append(timesheet)

# 2. Test the Application Service in Pure Isolation (Unit Test)
def test_timesheet_service_successfully_normalizes():
    fake_repo = InMemoryTimesheetRepository()
    service = TimesheetApplicationService(repository=fake_repo)
    
    # Execute reality (the actual, unmocked domain logic)
    service.submit_factory_timesheet(employee_id="E-123", hours=8.5, factory_id="FAC_ALPHA")
    
    assert len(fake_repo.database) == 1
    assert fake_repo.database[0].employee_id == "E-123"

# 3. Test the FastAPI Routing Layer via Dependency Overrides (Integration Test)
@pytest.fixture
def test_client():
    fake_repo = InMemoryTimesheetRepository()
    mock_service = TimesheetApplicationService(repository=fake_repo)
    
    # Overriding Dependency Injection in FastAPI
    app.dependency_overrides[get_timesheet_service] = lambda: mock_service
    yield TestClient(app)
    app.dependency_overrides.clear()

def test_timesheet_api_endpoint_returns_201(test_client):
    payload = {"employee_id": "E-123", "hours": 8.5, "factory_id": "FAC_ALPHA"}
    response = test_client.post("/api/v1/timesheets/submit", json=payload)
    
    assert response.status_code == 201
    assert response.json()["status"] == "success"
```
