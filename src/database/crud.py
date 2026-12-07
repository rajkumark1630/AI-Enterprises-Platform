from sqlalchemy.orm import Session

from src.database.models import (
    Customer,
    SupportTicket,
    ApprovalRequest
)

# -------------------------
# CUSTOMER CRUD
# -------------------------
def create_customer(db: Session, customer_data: dict):
    customer = Customer(**customer_data)
    db.add(customer)
    db.commit()
    db.refresh(customer)
    return customer

def get_customer(db: Session, customer_id: str):
    return (
        db.query(Customer)
        .filter(Customer.customer_id == customer_id)
        .first()
    )

def get_all_customers(db: Session):
    return db.query(Customer).all()

def update_customer(db: Session, customer_id: str, update_data: dict):
    customer = get_customer(db, customer_id)

    if not customer:
        return None

    for key, value in update_data.items():
        if hasattr(customer, key) and key not in ("id", "customer_id"):
            setattr(customer, key, value)

    db.commit()
    db.refresh(customer)
    return customer

def delete_customer(db: Session, customer_id: str):
    customer = get_customer(db, customer_id)

    if not customer:
        return False

    db.delete(customer)
    db.commit()
    return True

# -------------------------
# SUPPORT TICKET CRUD
# -------------------------
def create_ticket(db: Session, ticket_data: dict):
    ticket = SupportTicket(**ticket_data)
    db.add(ticket)
    db.commit()
    db.refresh(ticket)
    return ticket

def get_ticket(db: Session, ticket_id: str):
    return (
        db.query(SupportTicket)
        .filter(SupportTicket.ticket_id == ticket_id)
        .first()
    )

def get_all_tickets(db: Session):
    return db.query(SupportTicket).all()

def update_ticket(db: Session, ticket_id: str, update_data: dict):
    ticket = get_ticket(db, ticket_id)

    if not ticket:
        return None

    for key, value in update_data.items():
        if hasattr(ticket, key) and key not in ("id", "ticket_id"):
            setattr(ticket, key, value)

    db.commit()
    db.refresh(ticket)
    return ticket

# -------------------------
# APPROVAL CRUD
# -------------------------
def create_approval(db: Session, approval_data: dict):
    approval = ApprovalRequest(**approval_data)
    db.add(approval)
    db.commit()
    db.refresh(approval)
    return approval

def get_approval(db: Session, request_id: str):
    return (
        db.query(ApprovalRequest)
        .filter(ApprovalRequest.request_id == request_id)
        .first()
    )

def update_approval_status(
    db: Session,
    request_id: str,
    status: str
):
    approval = get_approval(db, request_id)

    if not approval:
        return None

    approval.status = status
    db.commit()
    db.refresh(approval)
    return approval

def get_all_approvals(db: Session):
    return db.query(ApprovalRequest).all()