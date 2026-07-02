# Clean Code & SOLID (Reference)

## The Concept
To maximize efficiency and prevent context saturation (God Functions), code generation must relentlessly adhere to SOLID principles. By distilling complex processes into pure functions and enforcing explicit type-hinting, we provide definitive, deterministic guardrails. 

In the frontend React architecture, rather than requiring custom React UI components every time a new factory plugin is introduced, the system employs a Low-Code configuration strategy using standardized JSON schemas.

## Code Examples

### The Bad Way: God Functions and Implicit Typing
```python
# --- BAD WAY ---
from fastapi import APIRouter
from src.database import SessionLocal

router = APIRouter()

@router.post("/process_payroll")
def process_timesheet(req):
    # BAD RULE VIOLATION: No type hinting. Pure business logic mixed with HTTP/DB.
    db = SessionLocal()
    try:
        if req["hours_worked"] > 40:
            pay = (40 * req["base_rate"]) + ((req["hours_worked"] - 40) * req["base_rate"] * 1.5)
        else:
            pay = req["hours_worked"] * req["base_rate"]
            
        db.execute(f"INSERT INTO payroll_ledger (gross_pay) VALUES ({pay})") 
        db.commit()
        return {"status": "success"}
    finally:
        db.close()
```

### The Good Way: Layer Segregation, Strict Typing, and DTOs
```python
# --- GOOD WAY ---
from pydantic import BaseModel, Field
from fastapi import APIRouter, Depends

# 1. The DTO
class PayrollCalculationCommandDTO(BaseModel):
    employee_id: int = Field(..., gt=0)
    hours_worked: float = Field(..., ge=0)
    base_rate: float = Field(..., gt=0)

# 2. Pure Business Logic (Domain Layer)
class PayrollCalculator:
    OVERTIME_THRESHOLD: float = 40.0
    OVERTIME_MULTIPLIER: float = 1.5

    @classmethod
    def calculate_gross_pay(cls, hours: float, rate: float) -> float:
        if hours <= cls.OVERTIME_THRESHOLD:
            return hours * rate
        regular_pay = cls.OVERTIME_THRESHOLD * rate
        overtime_pay = (hours - cls.OVERTIME_THRESHOLD) * rate * cls.OVERTIME_MULTIPLIER
        return regular_pay + overtime_pay

# 3. Application Service
class PayrollService:
    def __init__(self, repository: PayrollRepositoryPort):
        self.repository = repository
        
    def execute_payroll(self, command: PayrollCalculationCommandDTO) -> float:
        gross_pay = PayrollCalculator.calculate_gross_pay(command.hours_worked, command.base_rate)
        self.repository.save_ledger_entry(command.employee_id, gross_pay)
        return gross_pay

# 4. The Router
router = APIRouter()

@router.post("/process_payroll", response_model=dict)
def process_payroll_endpoint(
    command: PayrollCalculationCommandDTO,
    service: PayrollService = Depends(get_payroll_service_dependency)
):
    gross_pay = service.execute_payroll(command)
    return {"status": "success", "gross_pay": gross_pay}
```

### The Good Way: Low-Code JSON UI Configuration (React/TypeScript)
```json
// plugins/factory_alpha/ui_schema.json
{
  "factoryId": "FACTORY_ALPHA",
  "pluginVersion": "1.0.0",
  "formFields": [
    {
      "name": "shift_code",
      "type": "select",
      "options": ["MORNING_A", "NIGHT_B", "WEEKEND_C"],
      "required": true,
      "label": "Factory Shift Code"
    }
  ]
}
```
