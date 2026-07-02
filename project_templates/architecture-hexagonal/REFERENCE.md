# Architecture & Modularity (Reference)

## The Concept
In a Modular Monolith, a single application process is divided internally into fiercely independent modules. The defining characteristic of a successful modular architecture is that dependencies must remain unidirectional and intentional. To achieve this, the ERP employs Hexagonal Architecture (Ports and Adapters). The core business logic (the inner hexagon) defines interfaces, known as "Ports," which specify exactly what the core requires to interact with the outside world. The outside world implements these interfaces as "Adapters".

For the diverse factory timesheet formats, we implement the Strategy/Plugin pattern. The core system defines a `TimesheetParserPort` interface. Each factory integration is a separate module that implements this interface and registers itself dynamically into a central registry upon application startup.

## Code Examples

### The Bad Way: God Module with Tightly Coupled Imports
```python
# --- BAD WAY ---
# src/core_accounting/api/router.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
# BAD RULE VIOLATION: Direct import of another module's internal DB model
from src.core_hr.infrastructure.database.models import EmployeeORM  
from src.infrastructure.database import get_db

router = APIRouter()

@router.post("/process_factory_timesheet")
def process_timesheet(factory_id: str, file_path: str, db: Session = Depends(get_db)):
    # BAD RULE VIOLATION: Accounting module reaching into HR tables directly
    employees = db.query(EmployeeORM).filter(EmployeeORM.factory_id == factory_id).all()
    
    # BAD RULE VIOLATION: Hardcoding factory-specific parsing inside the core
    if factory_id == "FACTORY_ALPHA":
        pass
```

### The Good Way: Hexagonal Ports, Plugin Registry, and Import Linter Contracts
```python
# --- GOOD WAY ---

# 1. The Port (Domain Layer)
from abc import ABC, abstractmethod
from typing import List
from src.core_timesheets.domain.models import NormalizedTimesheet

class FactoryParserPort(ABC):
    @abstractmethod
    def parse_timesheet(self, raw_bytes: bytes) -> List[NormalizedTimesheet]:
        pass

# 2. The Plugin Registry (Infrastructure Layer)
from typing import Dict, Type

class ParserPluginRegistry:
    _registry: Dict[str, Type[FactoryParserPort]] = {}

    @classmethod
    def register(cls, factory_id: str):
        def wrapper(wrapped_class: Type[FactoryParserPort]):
            cls._registry[factory_id] = wrapped_class
            return wrapped_class
        return wrapper

    @classmethod
    def get_parser(cls, factory_id: str) -> FactoryParserPort:
        if factory_id not in cls._registry:
            raise ValueError(f"No parser plugin registered for factory: {factory_id}")
        return cls._registry[factory_id]()

# 3. The Plugin Implementation (Adapter Layer - Loaded dynamically)
@ParserPluginRegistry.register("FACTORY_ALPHA")
class FactoryAlphaExcelParser(FactoryParserPort):
    def parse_timesheet(self, raw_bytes: bytes) -> List[NormalizedTimesheet]:
        return [NormalizedTimesheet(employee_id="E-001", hours_worked=8.5)]
```
