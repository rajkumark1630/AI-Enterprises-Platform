from src.database.database import Base, engine
from src.database.models import Customer, SupportTicket, ApprovalRequest


Base.metadata.create_all(bind=engine)


print("Database tables created successfully!")
print("1. customers")
print("2. support_tickets")
print("3. approval_requests")