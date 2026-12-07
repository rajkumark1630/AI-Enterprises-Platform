from src.database.database import SessionLocal
from src.database import crud


db = SessionLocal()


try:
    # 1. Create Customer
    customer_data = {
        "customer_id": "CUST1001",
        "name": "Arun Kumar",
        "email": "arun@example.com",
        "age": 28,
        "monthly_spend": 5000,
        "tenure_months": 12
    }


    customer = crud.create_customer(db, customer_data)
    print("\nCustomer Created:", customer.name)


    # 2. Read Customer
    customer = crud.get_customer(db, "CUST1001")
    print("Customer Retrieved:", customer.customer_id)


    # 3. Update Customer
    updated = crud.update_customer(
        db,
        "CUST1001",
        {"monthly_spend": 6500}
    )
    print("Updated Monthly Spend:", updated.monthly_spend)


    # 4. Create Support Ticket
    ticket_data = {
        "ticket_id": "TKT1001",
        "customer_id": "CUST1001",
        "ticket_text": "Payment failed during transaction",
        "category": "Payment",
        "priority": "High"
    }


    ticket = crud.create_ticket(db, ticket_data)
    print("Ticket Created:", ticket.ticket_id)


    # 5. Create Approval
    approval_data = {
        "request_id": "APR1001",
        "action": "Refund customer payment",
        "reason": "Customer payment failed",
        "status": "pending"
    }


    approval = crud.create_approval(db, approval_data)
    print("Approval Created:", approval.request_id)


    # 6. Update Approval
    approval = crud.update_approval_status(
        db,
        "APR1001",
        "approved"
    )
    print("Approval Status:", approval.status)


    print("\nAll Database Tests Completed Successfully!")


except Exception as error:
    db.rollback()
    print("Database Test Error:", error)


finally:
    db.close()