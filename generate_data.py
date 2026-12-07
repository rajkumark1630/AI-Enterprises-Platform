import os
import json
import random
import pandas as pd
import numpy as np


from pathlib import Path


random.seed(42)
np.random.seed(42)


ROOT = Path(__file__).parent


# Create folders
folders = [
    "data/raw",
    "data/processed",
    "data/external",
    "documents/policies",
    "documents/resumes",
    "documents/evaluations",
    "reports/charts"
]


for folder in folders:
    (ROOT / folder).mkdir(parents=True, exist_ok=True)


# 1. Customers dataset
customers = []


for i in range(1, 1001):
    customers.append({
        "customer_id": i,
        "name": f"Customer_{i}",
        "age": random.randint(20, 65),
        "city": random.choice(["Chennai", "Bangalore", "Mumbai", "Delhi", "Kochi"]),
        "plan": random.choice(["Basic", "Premium", "Enterprise"]),
        "monthly_spend": random.randint(500, 10000),
        "tenure_months": random.randint(1, 60),
        "support_calls": random.randint(0, 15),
        "last_purchase_days": random.randint(1, 180),
        "churn": random.choice([0, 0, 0, 1])
    })


customers_df = pd.DataFrame(customers)
customers_df.to_csv(ROOT / "data/raw/customers.csv", index=False)


# 2. Sales dataset
sales = []


for i in range(1, 3001):
    sales.append({
        "transaction_id": i,
        "customer_id": random.randint(1, 1000),
        "product": random.choice(["Laptop", "Mobile", "Tablet", "Software"]),
        "quantity": random.randint(1, 5),
        "amount": random.randint(1000, 100000),
        "sales_date": pd.Timestamp("2025-01-01")
                      + pd.Timedelta(days=random.randint(0, 330))
    })


sales_df = pd.DataFrame(sales)
sales_df.to_csv(ROOT / "data/raw/sales.csv", index=False)


# 3. Employee dataset
employees = []


for i in range(1, 101):
    employees.append({
        "employee_id": i,
        "employee_name": f"Employee_{i}",
        "department": random.choice(
            ["IT", "HR", "Finance", "Sales", "Support"]
        ),
        "salary": random.randint(25000, 120000),
        "experience": random.randint(1, 15)
    })


pd.DataFrame(employees).to_csv(
    ROOT / "data/raw/employees.csv", index=False
)


# 4. Support tickets
tickets = []


categories = ["Billing", "Technical", "Account", "Delivery"]
priorities = ["Low", "Medium", "High", "Critical"]


ticket_texts = [
    "My payment was deducted twice",
    "Application is not working",
    "I cannot login to my account",
    "My order delivery is delayed",
    "Please refund my payment",
    "I am unhappy with customer support",
    "The product is not working properly",
    "I need help with my subscription"
]


for i in range(1, 1001):
    tickets.append({
        "ticket_id": i,
        "customer_id": random.randint(1, 1000),
        "ticket_text": random.choice(ticket_texts),
        "category": random.choice(categories),
        "priority": random.choice(priorities),
        "sentiment": random.choice(["Positive", "Neutral", "Negative"]),
        "intent": random.choice(
            ["Refund", "Complaint", "Information", "Technical Help"]
        )
    })


pd.DataFrame(tickets).to_csv(
    ROOT / "data/raw/support_tickets.csv", index=False
)


# 5. Feedback dataset
feedback = []


for i in range(1, 501):
    feedback.append({
        "feedback_id": i,
        "customer_id": random.randint(1, 1000),
        "rating": random.randint(1, 5),
        "feedback": random.choice([
            "Excellent service",
            "Good experience",
            "Average experience",
            "Poor customer service",
            "Very disappointed"
        ])
    })


pd.DataFrame(feedback).to_csv(
    ROOT / "data/raw/feedback.csv", index=False
)


# 6. Resume dataset
resumes = []


for i in range(1, 101):
    resumes.append({
        "candidate_id": i,
        "name": f"Candidate_{i}",
        "skills": random.choice([
            ["Python", "SQL", "Machine Learning"],
            ["Java", "Spring Boot", "SQL"],
            ["React", "JavaScript", "HTML"],
            ["Python", "FastAPI", "NLP"]
        ]),
        "experience_years": random.randint(0, 10),
        "education": random.choice([
            "B.E Computer Science",
            "B.Tech IT",
            "MCA",
            "M.Sc Computer Science"
        ])
    })


with open(ROOT / "data/raw/resumes.json", "w") as f:
    json.dump(resumes, f, indent=4)


# 7. External API simulation data
external = []


for i in range(1, 1001):
    external.append({
        "customer_id": i,
        "customer_region": random.choice(["South", "North", "East", "West"]),
        "customer_status": random.choice(["Active", "Inactive"]),
        "loyalty_points": random.randint(0, 10000)
    })


with open(ROOT / "data/external/external_customers.json", "w") as f:
    json.dump(external, f, indent=4)


# 8. Excel dataset
customers_df.to_excel(
    ROOT / "data/raw/customers.xlsx", index=False
)


# 9. Generate 55 internal documents
policy_docs = [
    "Refund Policy",
    "Customer Support Policy",
    "Employee Leave Policy",
    "Data Privacy Policy",
    "Information Security Policy",
    "Customer Escalation Policy",
    "Sales Approval Policy",
    "Recruitment Policy",
    "Remote Work Policy",
    "Expense Reimbursement Policy",
    "Password Security Policy"
]


for i in range(1, 56):
    topic = policy_docs[(i - 1) % len(policy_docs)]


    content = f"""
DOCUMENT ID: DOC-{i}
TITLE: {topic}
SECTION: Section {i}
DATE: 2026-01-01


Purpose:
This document describes the fictional company policy.


Policy Details:
Employees must follow the approved company procedures.
Customer information must be handled securely.
All customer complaints must be recorded.
Refund requests require verification and approval.
Sensitive information must not be shared externally.


Approval:
High-risk business operations require manager approval.


Note:
This is synthetic training content created for the project.
"""


    path = ROOT / "documents/policies" / f"policy_{i}.txt"
    path.write_text(content, encoding="utf-8")


# 10. Golden RAG evaluation questions
golden_questions = []


for i in range(1, 26):
    golden_questions.append({
        "question_id": i,
        "question": f"What are the company policy requirements? Question {i}",
        "expected_topic": policy_docs[(i - 1) % len(policy_docs)],
        "expected_answer": "Follow approved company procedures and obtain approval for high-risk actions."
    })


with open(ROOT / "data/raw/golden_questions.json", "w") as f:
    json.dump(golden_questions, f, indent=4)


print("\n===================================")
print("ENTERPRISE AI DATA GENERATION DONE")
print("===================================")
print("Customers: 1000")
print("Sales: 3000")
print("Employees: 100")
print("Support Tickets: 1000")
print("Feedback: 500")
print("Resumes: 100")
print("Internal Documents: 55")
print("Golden Questions: 25")
print("\nCheck data/raw and documents folders.")