# Database Design (Reference)

## The Concept
To support dozens of unique factory plugins without continuous DB migrations, we use a "Hybrid Schema". Primary fields required for global reporting (e.g., primary keys, foreign keys, total hours) are modeled as strict relational columns. Variable, factory-specific data is encapsulated within a single PostgreSQL `JSONB` column. 

To enforce strict typing at the boundary, we leverage SQLAlchemy's `TypeDecorator` to transparently bridge the gap between PostgreSQL `JSONB` data and Pydantic V2 models.

## Code Examples

### The Bad Way: Unstructured Dicts
```python
# --- BAD WAY ---
from sqlalchemy import Column, Integer, JSON, Float
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class TimesheetRecordORM(Base):
    __tablename__ = "core_timesheets"
    id = Column(Integer, primary_key=True)
    employee_id = Column(Integer, nullable=False)
    hours_worked = Column(Float, nullable=False)
    
    # BAD RULE VIOLATION: Unvalidated raw dictionary
    factory_metadata = Column(JSON, nullable=True)

def calculate_bonus(record: TimesheetRecordORM) -> float:
    # VULNERABLE: Missing keys, typos
    bonus_multiplier = record.factory_metadata.get("hazard_multiplier", 1.0)
    return record.hours_worked * bonus_multiplier
```

### The Good Way: SQLAlchemy TypeDecorators with Pydantic V2
```python
# --- GOOD WAY ---
import json
from typing import Any, Type, Optional
from sqlalchemy.types import TypeDecorator
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Index
from pydantic import BaseModel, ValidationError

class Base(DeclarativeBase):
    pass

class PydanticJSONBType(TypeDecorator):
    impl = JSONB
    cache_ok = True

    def __init__(self, pydantic_type: Type[BaseModel]):
        super().__init__()
        self.pydantic_type = pydantic_type

    def process_bind_param(self, value: Optional[BaseModel], dialect: Any) -> Optional[dict]:
        if value is None:
            return None
        return value.model_dump(mode='json')

    def process_result_value(self, value: Optional[dict], dialect: Any) -> Optional[BaseModel]:
        if value is None:
            return None
        try:
            return self.pydantic_type.model_validate(value)
        except ValidationError as e:
            raise ValueError(f"Database corruption: Invalid JSON schema detected. {e}")

class FactoryTimesheetMetadata(BaseModel):
    shift_code: str
    hazard_multiplier: float = 1.0

class TimesheetRecordORM(Base):
    __tablename__ = "core_timesheets"
    id: Mapped[int] = mapped_column(primary_key=True)
    employee_id: Mapped[int] = mapped_column(nullable=False)
    hours_worked: Mapped[float] = mapped_column(nullable=False)
    
    # GOOD: Hybrid column explicitly typed with Pydantic
    metadata_payload: Mapped[Optional[FactoryTimesheetMetadata]] = mapped_column(
        PydanticJSONBType(FactoryTimesheetMetadata), 
        nullable=True
    )

# Apply GIN Index
Index("idx_timesheet_metadata_gin", TimesheetRecordORM.metadata_payload, postgresql_using="gin")
```
