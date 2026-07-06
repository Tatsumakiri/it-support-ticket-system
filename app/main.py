from datetime import datetime, timezone
from typing import Optional
from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from app import models, schemas
from app.database import Base, engine, get_db

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="IT Support Ticket System",
    description="A simple ticket management API for IT support and operations practice.",
    version="0.1.0",
)


@app.get("/")
def read_root():
    return {
        "message": "IT Support Ticket System API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "ok"
    }


@app.post("/tickets", response_model=schemas.TicketResponse)
def create_ticket(ticket: schemas.TicketCreate, db: Session = Depends(get_db)):
    new_ticket = models.Ticket(
        title=ticket.title,
        description=ticket.description,
        category=ticket.category,
        priority=ticket.priority,
        requester_name=ticket.requester_name,
        assigned_to=ticket.assigned_to,
    )

    db.add(new_ticket)
    db.commit()
    db.refresh(new_ticket)

    return new_ticket

@app.get("/tickets", response_model=list[schemas.TicketResponse])
def get_tickets(
    status: Optional[str] = None,
    priority: Optional[str] = None,
    category: Optional[str] = None,
    assigned_to: Optional[str] = None,
    db: Session = Depends(get_db),
):
    query = db.query(models.Ticket)

    if status is not None:
        query = query.filter(models.Ticket.status == status)

    if priority is not None:
        query = query.filter(models.Ticket.priority == priority)

    if category is not None:
        query = query.filter(models.Ticket.category == category)

    if assigned_to is not None:
        query = query.filter(models.Ticket.assigned_to == assigned_to)

    tickets = query.order_by(models.Ticket.id.desc()).all()
    return tickets

@app.get("/tickets/{ticket_id}", response_model=schemas.TicketResponse)
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()

    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")

    return ticket

@app.get("/tickets/{ticket_id}", response_model=schemas.TicketResponse)
def get_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()

    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")

    return ticket

@app.patch("/tickets/{ticket_id}/status", response_model=schemas.TicketResponse)
@app.patch("/tickets/{ticket_id}/status", response_model=schemas.TicketResponse)
def update_ticket_status(
    ticket_id: int,
    status_update: schemas.TicketStatusUpdate,
    db: Session = Depends(get_db),
):
    ticket = db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()

    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")

    ticket.status = status_update.status

    if status_update.status == schemas.TicketStatus.closed:
        ticket.closed_at = datetime.now(timezone.utc)
    else:
        ticket.closed_at = None

    db.commit()
    db.refresh(ticket)

    return ticket

@app.patch("/tickets/{ticket_id}/assignee", response_model=schemas.TicketResponse)
def update_ticket_assignee(
    ticket_id: int,
    assignee_update: schemas.TicketAssigneeUpdate,
    db: Session = Depends(get_db),
):
    ticket = db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()

    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")

    ticket.assigned_to = assignee_update.assigned_to

    db.commit()
    db.refresh(ticket)

    return ticket

@app.patch("/tickets/{ticket_id}/priority", response_model=schemas.TicketResponse)
def update_ticket_priority(
    ticket_id: int,
    priority_update: schemas.TicketPriorityUpdate,
    db: Session = Depends(get_db),
):
    ticket = db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()

    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")

    ticket.priority = priority_update.priority

    db.commit()
    db.refresh(ticket)

    return ticket

@app.delete("/tickets/{ticket_id}")
def delete_ticket(ticket_id: int, db: Session = Depends(get_db)):
    ticket = db.query(models.Ticket).filter(models.Ticket.id == ticket_id).first()

    if ticket is None:
        raise HTTPException(status_code=404, detail="Ticket not found")

    db.delete(ticket)
    db.commit()

    return {
        "message": "Ticket deleted successfully",
        "deleted_ticket_id": ticket_id
    }