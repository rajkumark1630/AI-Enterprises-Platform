import os
import secrets
import sys
from pathlib import Path


from dotenv import load_dotenv
from fastapi import (
    FastAPI,
    Depends,
    HTTPException,
    UploadFile,
    File,
    Form
)
from fastapi.security import APIKeyHeader
from fastapi.middleware.cors import CORSMiddleware
from fastapi.encoders import jsonable_encoder
from pydantic import BaseModel, Field
from pypdf import PdfReader
from sqlalchemy.orm import Session


# Project root
ROOT = Path(__file__).resolve().parents[2]


if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


# Load environment variables
load_dotenv(ROOT / ".env")


# Project imports
from src.ml.predict import CustomerPrediction
from src.nlp.ticket_predict import TicketPredictor
from src.document_ai.analyzer import ResumeAnalyzer
from src.agent.business_agent import BusinessAgent
from src.agent.approval import ApprovalManager
from src.api.streaming import router as streaming_router
from src.rag.rag_pipeline import generate_rag_answer


# Database imports
from src.database.database import get_db
from src.database import crud




# FastAPI application
app = FastAPI(
    title="Enterprise AI Customer Intelligence Platform",
    description="Enterprise AI Customer Intelligence & Operations APIs",
    version="1.0.0"
)




# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)




# API Key Security
API_KEY = os.getenv("API_ACCESS_KEY")


if not API_KEY:
    raise RuntimeError("API_ACCESS_KEY missing in .env file")


api_key_header = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)




async def verify_api_key(
    api_key: str = Depends(api_key_header)
):
    if not api_key or not secrets.compare_digest(
        api_key, API_KEY
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid or missing API Key"
        )


    return api_key




# Initialize AI components
predictor = CustomerPrediction()
ticket_predictor = TicketPredictor()
resume_analyzer = ResumeAnalyzer()
business_agent = BusinessAgent()
approval_manager = ApprovalManager()




# ---------------------------------
# REQUEST MODELS
# ---------------------------------


class CustomerInput(BaseModel):
    age: int
    city: str
    plan: str
    monthly_spend: float
    tenure_months: int
    support_calls: int
    last_purchase_days: int




class TicketInput(BaseModel):
    ticket_text: str = Field(min_length=3)




class AgentInput(BaseModel):
    request: str = Field(min_length=3)




class ApprovalInput(BaseModel):
    action: str
    reason: str




class ApprovalDecision(BaseModel):
    request_id: str




class RAGQuery(BaseModel):
    question: str = Field(min_length=3)




# Database Customer Models
class CustomerCreate(BaseModel):
    customer_id: str
    name: str
    email: str | None = None
    age: int | None = None
    monthly_spend: float = 0.0
    tenure_months: int = 0




class CustomerUpdate(BaseModel):
    name: str | None = None
    email: str | None = None
    age: int | None = None
    monthly_spend: float | None = None
    tenure_months: int | None = None




# ---------------------------------
# HOME API
# ---------------------------------


@app.get("/")
async def home():
    return {
        "message": "Enterprise AI Platform is running",
        "status": "success"
    }




# ---------------------------------
# HEALTH API
# ---------------------------------


@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }




# ---------------------------------
# CUSTOMER CHURN PREDICTION
# ---------------------------------


@app.post("/predict/churn")
async def predict_churn(
    customer: CustomerInput,
    api_key: str = Depends(verify_api_key)
):
    return predictor.predict_churn(
        customer.model_dump()
    )




# ---------------------------------
# REVENUE PREDICTION
# ---------------------------------


@app.post("/predict/revenue")
async def predict_revenue(
    customer: CustomerInput,
    api_key: str = Depends(verify_api_key)
):
    return predictor.predict_revenue(
        customer.model_dump()
    )




# ---------------------------------
# CUSTOMER SEGMENTATION
# ---------------------------------


@app.post("/predict/segment")
async def predict_segment(
    customer: CustomerInput,
    api_key: str = Depends(verify_api_key)
):
    return predictor.predict_segment(
        customer.model_dump()
    )




# ---------------------------------
# TICKET CLASSIFICATION
# ---------------------------------


@app.post("/tickets/classify")
async def classify_ticket(
    ticket: TicketInput,
    api_key: str = Depends(verify_api_key)
):
    return ticket_predictor.predict(
        ticket.ticket_text
    )




# ---------------------------------
# RESUME ANALYSIS
# ---------------------------------


@app.post("/resume/analyze")
async def analyze_resume(
    file: UploadFile = File(...),
    job_description: str = Form(""),
    api_key: str = Depends(verify_api_key)
):
    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported"
        )


    try:
        reader = PdfReader(file.file)


        resume_text = "\n".join(
            page.extract_text() or ""
            for page in reader.pages
        )


        if not resume_text.strip():
            raise HTTPException(
                status_code=400,
                detail="No readable text found in PDF"
            )


        analysis = resume_analyzer.analyze_resume(
            resume_text,
            job_description
        )


        return {
            "filename": file.filename,
            "status": "success",
            "analysis": analysis
        }


    except HTTPException:
        raise


    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Resume analysis failed: {error}"
        ) from error


    finally:
        await file.close()




# ---------------------------------
# BUSINESS AI AGENT
# ---------------------------------


@app.post("/agent/analyze")
async def analyze_business_request(
    data: AgentInput,
    api_key: str = Depends(verify_api_key)
):
    return business_agent.analyze_request(
        data.request
    )




# ---------------------------------
# HUMAN-IN-THE-LOOP APPROVAL
# ---------------------------------


@app.post("/approval/request")
async def create_approval(
    data: ApprovalInput,
    api_key: str = Depends(verify_api_key)
):
    return approval_manager.request_approval(
        data.action,
        data.reason
    )




@app.post("/approval/approve")
async def approve_request(
    data: ApprovalDecision,
    api_key: str = Depends(verify_api_key)
):
    return approval_manager.approve_request(
        data.request_id
    )




@app.post("/approval/reject")
async def reject_request(
    data: ApprovalDecision,
    api_key: str = Depends(verify_api_key)
):
    return approval_manager.reject_request(
        data.request_id
    )




# ---------------------------------
# RAG DOCUMENT Q&A
# ---------------------------------


@app.post("/rag/query")
async def rag_query(
    data: RAGQuery,
    api_key: str = Depends(verify_api_key)
):
    try:
        return generate_rag_answer(data.question)


    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"RAG query failed: {error}"
        ) from error




# ---------------------------------
# DATABASE - CREATE CUSTOMER
# ---------------------------------


@app.post("/database/customers")
def create_customer_api(
    data: CustomerCreate,
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_api_key)
):
    try:
        existing = crud.get_customer(db, data.customer_id)


        if existing:
            raise HTTPException(
                status_code=409,
                detail="Customer ID already exists"
            )


        customer = crud.create_customer(
            db,
            data.model_dump()
        )


        return jsonable_encoder(customer)


    except HTTPException:
        raise


    except Exception as error:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Customer creation failed: {error}"
        ) from error




# ---------------------------------
# DATABASE - GET ALL CUSTOMERS
# ---------------------------------


@app.get("/database/customers")
def get_customers_api(
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_api_key)
):
    customers = crud.get_all_customers(db)


    return jsonable_encoder(customers)




# ---------------------------------
# DATABASE - GET CUSTOMER BY ID
# ---------------------------------


@app.get("/database/customers/{customer_id}")
def get_customer_api(
    customer_id: str,
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_api_key)
):
    customer = crud.get_customer(
        db,
        customer_id
    )


    if not customer:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )


    return jsonable_encoder(customer)




# ---------------------------------
# DATABASE - UPDATE CUSTOMER
# ---------------------------------


@app.put("/database/customers/{customer_id}")
def update_customer_api(
    customer_id: str,
    data: CustomerUpdate,
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_api_key)
):
    try:
        update_data = data.model_dump(exclude_unset=True)


        customer = crud.update_customer(
            db,
            customer_id,
            update_data
        )


        if not customer:
            raise HTTPException(
                status_code=404,
                detail="Customer not found"
            )


        return jsonable_encoder(customer)


    except HTTPException:
        raise


    except Exception as error:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Customer update failed: {error}"
        ) from error




# ---------------------------------
# DATABASE - DELETE CUSTOMER
# ---------------------------------


@app.delete("/database/customers/{customer_id}")
def delete_customer_api(
    customer_id: str,
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_api_key)
):
    deleted = crud.delete_customer(
        db,
        customer_id
    )


    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )


    return {
        "message": "Customer deleted successfully",
        "customer_id": customer_id
    }




# ---------------------------------
# STREAMING API
# ---------------------------------


app.include_router(
    streaming_router,
    dependencies=[Depends(verify_api_key)]
)