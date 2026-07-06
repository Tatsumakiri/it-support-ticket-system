from datetime import datetime
from enum import Enum
from typing import Optional

from pydantic import BaseModel

class TicketStatus(str, Enum):
    open = "open"
    in_progress = "in_progress"
    closed = "closed"


class TicketPriority(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"

class TicketCreate(BaseModel):
    title: str
    description: str
    category: TicketCategory
    priority: TicketPriority = TicketPriority.medium
    requester_name: str
    assigned_to: Optional[str] = None


class TicketResponse(BaseModel):
    id: int
    title: str
    description: str
    category: TicketCategory
    priority: TicketPriority
    status: TicketStatus
    requester_name: str
    assigned_to: Optional[str]
    created_at: datetime
    updated_at: datetime
    closed_at: Optional[datetime] = None

    class Config:
        from_attributes = True
        
class TicketStatusUpdate(BaseModel):
    status: TicketStatus


class TicketAssigneeUpdate(BaseModel):
    assigned_to: Optional[str] = None


class TicketPriorityUpdate(BaseModel):
    priority: TicketPriority
    
class TicketCategory(str, Enum):
    account = "Account"
    network = "Network"
    hardware = "Hardware"
    software = "Software"
    security = "Security"
    other = "Other"