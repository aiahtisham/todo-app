from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional, List

class Priority(Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"

@dataclass
class Task:
    id: int
    description: str
    is_completed: bool = False
    priority: Priority = Priority.LOW
    category: str = "General"
    due_at: Optional[datetime] = None
    recurrence: Optional[str] = None  # daily, weekly, monthly
    last_notified_at: Optional[datetime] = None
