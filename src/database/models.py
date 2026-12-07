from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    DateTime,
    Text
)
from sqlalchemy.sql import func

from src.database.database import Base

# Customer Table
class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(String(50), unique=True, index=True, nullable=False)
    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=True)
    age = Column(Integer, nullable=True)
    monthly_spend = Column(Float, default=0.0)
    tenure_months = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

# Support Ticket Table
class SupportTicket(Base):
    __tablename__ = "support_tickets"

    id = Column(Integer, primary_key=True, index=True)
    ticket_id = Column(String(50), unique=True, index=True, nullable=False)
    customer_id = Column(String(50), index=True, nullable=True)
    ticket_text = Column(Text, nullable=False)
    category = Column(String(100), nullable=True)
    priority = Column(String(50), nullable=True)
    status = Column(String(50), default="open")
    created_at = Column(DateTime(timezone=True), server_default=func.now())

# Approval Request Table
class ApprovalRequest(Base):
    __tablename__ = "approval_requests"

    id = Column(Integer, primary_key=True, index=True)
    request_id = Column(String(50), unique=True, index=True, nullable=False)
    action = Column(String(200), nullable=False)
    reason = Column(Text, nullable=True)
    status = Column(String(50), default="pending")
    created_at = Column(DateTime(timezone=True), server_default=func.now())