Enterprise AI Customer Intelligence & Operations Platform
An AI-powered platform designed to bring customer intelligence, machine learning predictions, support ticket classification, resume analysis, document search, and business operations into one application.

⸻

1. Project Overview
This project combines Python, Machine Learning, NLP, FastAPI, React, and SQLite to demonstrate an end-to-end Enterprise AI platform.
Main Features
Customer data processing and analysis
Customer churn prediction
Revenue prediction
Customer segmentation
Support ticket classification
Ticket sentiment and priority detection
Resume analysis using an LLM
Retrieval-Augmented Generation (RAG)
Business agent analysis
Human-in-the-Loop approval workflow
FastAPI backend services
API key authentication
Streaming response demonstration
React frontend interface
SQLite database integration

⸻

2. Technology Stack
Component
Technology
Programming Language
Python
Frontend
React.js
Frontend Build Tool
Vite
Backend
FastAPI
Machine Learning
Scikit-learn
Data Processing
Pandas, NumPy
NLP
TF-IDF, Logistic Regression
LLM Integration
OpenRouter API
Vector Database
ChromaDB
Embeddings
Sentence Transformers
Document Processing
PyPDF
Database
SQLite
ORM
SQLAlchemy
API Server
Uvicorn
API Testing
Swagger UI
Version Control
Git & GitHub

⸻

3. Project Folder Structure
AI-Enterprise-Platform/
│
├── artifacts/
│   ├── ml/
│   ├── nlp/
│   ├── chroma_db/
│   └── database/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── external/
│
├── documents/
│   ├── resumes/
│   │   └── sample_resume.pdf
│   │
│   └── rag_docs/
│       ├── policy.txt
│       ├── customer_support.txt
│       └── company_info.txt
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── vite.config.js
│
├── src/
│   ├── api/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   └── streaming.py
│   │
│   ├── database/
│   │   ├── __init__.py
│   │   ├── database.py
│   │   ├── models.py
│   │   └── crud.py
│   │
│   ├── document_ai/
│   │   ├── schemas.py
│   │   └── analyzer.py
│   │
│   ├── ml/
│   │   ├── train_models.py
│   │   └── predict.py
│   │
│   ├── nlp/
│   │   ├── train_ticket_model.py
│   │   ├── ticket_predict.py
│   │   └── entity_extractor.py
│   │
│   ├── rag/
│   │   ├── document_loader.py
│   │   ├── chunking.py
│   │   ├── vector_store.py
│   │   ├── retriever.py
│   │   └── rag_pipeline.py
│   │
│   └── agent/
│       ├── business_agent.py
│       └── approval.py
│
├── .env
├── .gitignore
├── requirements.txt
├── create_tables.py
├── test_database.py
└── README.md
Note: This is the documented project structure. Some folders or files may be created as development progresses.

⸻

4. System Requirements
Install the following software before running the project:
Python 3.11
Node.js and npm
Visual Studio Code
Git
Internet connection for OpenRouter API access

⸻

5. Backend Setup
Step 1: Open the project folder
Open the project in Visual Studio Code.
Step 2: Create a virtual environment
python -m venv venv
Step 3: Activate the virtual environment
Windows:
venv\Scripts\activate
Step 4: Install Python dependencies
pip install -r requirements.txt
If dependencies are missing, install them using:
pip install fastapi uvicorn python-multipart
pip install pandas numpy scikit-learn
pip install chromadb sentence-transformers pypdf
pip install sqlalchemy python-dotenv requests

⸻

6. Environment Configuration
Create a .env file in the project root directory.
OPENROUTER_API_KEY=your_openrouter_api_key
OPENROUTER_MODEL=openai/gpt-4o-mini


API_ACCESS_KEY=your_secure_api_key
Replace the placeholder values with your own credentials.
Security:
Never upload .env to GitHub.
Never expose API keys in frontend JavaScript.
Keep API keys private.
Use secure secret management for production deployment.

⸻

7. Machine Learning Module
The ML module provides customer intelligence through predictive models.
Models
Logistic Regression
Decision Tree
Random Forest
Linear Regression
Ridge Regression
Lasso Regression
K-Means Clustering
Model Training
Run:
python -m src.ml.train_models
Prediction Features
Churn prediction
Revenue prediction
Customer segmentation
Prediction Module
src/ml/predict.py
The prediction module loads the trained models from the artifacts/ml/ directory.

⸻

8. NLP – Support Ticket Classification
The NLP module analyses customer support messages.
Classification Features
Ticket category
Ticket intent
Ticket priority
Ticket sentiment
Basic entity extraction
Train NLP Models
python -m src.nlp.train_ticket_model
Prediction Module
src/nlp/ticket_predict.py
The trained models are stored in:
artifacts/nlp/

⸻

9. Resume Analysis – LLM Integration
The Resume Analyzer uses the OpenRouter API to analyse resume documents.
Features
Candidate name extraction
Skills identification
Education analysis
Experience analysis
Job suitability score
Strength identification
Skill gap analysis
Candidate recommendation
Main Files
src/document_ai/
    schemas.py
    analyzer.py
A sample resume is available at:
documents/resumes/sample_resume.pdf
The resume analysis endpoint accepts a PDF file and an optional job description.

⸻

10. Retrieval-Augmented Generation (RAG)
The RAG module retrieves relevant document content and uses an LLM to generate an answer based on the retrieved context.
RAG Workflow
Load documents.
Split documents into smaller chunks.
Generate embeddings.
Store embeddings in ChromaDB.
Retrieve relevant chunks.
Send retrieved context to the LLM.
Generate an answer with source information.
Main Files
src/rag/
    document_loader.py
    chunking.py
    vector_store.py
    retriever.py
    rag_pipeline.py
Knowledge Documents
documents/rag_docs/
    policy.txt
    customer_support.txt
    company_info.txt
Current implementation: Basic vector-based retrieval using sample documents. Hybrid search and large-scale 50+ document processing are not yet implemented.

⸻

11. Business Agent and Approval Workflow
The business agent analyses incoming requests and supports business operations.
Features
Business request analysis
Action identification
Approval request creation
Approval workflow
Approve or reject actions
Main Files
src/agent/
    business_agent.py
    approval.py
Current implementation: The business agent uses rule-based logic. Approval requests are maintained in memory and are not yet connected to persistent database storage.

⸻

12. Database Integration
SQLite is used for local database storage.
Database Structure
src/database/
    database.py
    models.py
    crud.py
Database Tables
Customers
Support Tickets
Approval Requests
Create Database Tables
python create_tables.py
Run Database Tests
python test_database.py
Note: Customer CRUD API integration requires additional debugging and validation before it can be considered complete.

⸻

13. FastAPI Backend
FastAPI provides REST API endpoints for the AI modules.
Start Backend Server
Run this command from the project root:
uvicorn src.api.main:app --reload
Backend URL:
http://127.0.0.1:8000
Swagger API Documentation
Open:
http://127.0.0.1:8000/docs
Main API Endpoints
Method
Endpoint
Purpose
GET
/
Home endpoint
GET
/health
Health check
POST
/predict/churn
Churn prediction
POST
/predict/revenue
Revenue prediction
POST
/predict/segment
Customer segmentation
POST
/tickets/classify
Ticket classification
POST
/resume/analyze
Resume analysis
POST
/agent/analyze
Business agent
POST
/approval/request
Create approval request
POST
/approval/approve
Approve request
POST
/approval/reject
Reject request
POST
/rag/query
RAG question answering
GET
/stream
Streaming demonstration
Database endpoints are also defined in the backend, but require further testing.

⸻

14. API Authentication
The backend uses API key authentication through the X-API-Key header.
Swagger Authentication
Open /docs.
Click Authorize.
Enter the API key configured in .env.
Click Authorize again.
Test the protected API endpoints.
Enter the raw API key, without adding Bearer.
Expected responses:
200 OK – Request successful.
401 Unauthorized – Missing or invalid API key.
409 Conflict – Duplicate record or conflicting data.
500 Internal Server Error – Backend processing error.

⸻

15. React Frontend Setup
Open a new VS Code terminal.
Navigate to the frontend directory:
cd frontend
Install frontend dependencies:
npm install
Start the frontend:
npm run dev
Frontend URL:
http://localhost:5173
The Vite development proxy forwards /api requests to the FastAPI backend and adds the configured API key from the server-side environment.
Restart Vite after changing proxy or environment configuration.

⸻

16. Run the Complete Application
Run the backend and frontend in separate terminals.
Terminal 1 – Backend
venv\Scripts\activate
uvicorn src.api.main:app --reload
Terminal 2 – Frontend
cd frontend
npm run dev
Application URLs
Service
URL
React Frontend
http://localhost:5173
FastAPI Backend
http://127.0.0.1:8000
Swagger Documentation
http://127.0.0.1:8000/docs
Health Check
http://127.0.0.1:8000/health
Keep both terminals running while using the application.

⸻

17. Testing Checklist
☐ Backend server starts successfully.
☐ Frontend server starts successfully.
☐ Health check API works.
☐ API key authentication works.
☐ Churn prediction API works.
☐ Revenue prediction API works.
☐ Customer segmentation API works.
☐ Ticket classification API works.
☐ Resume analysis API works.
☐ Business agent API works.
☐ Approval workflow works.
☐ RAG question answering works.
☐ Streaming API works.
☐ React frontend connects to backend.
☐ Database operations are validated.

⸻

18. Current Project Limitations
This is a development and demonstration project. The following items need additional work before production use:
ML models currently use synthetic training data.
Model performance does not establish real-world business accuracy.
NLP models use generated sample ticket data.
Entity extraction is based on regular expressions.
RAG currently uses basic vector retrieval and three sample documents.
Hybrid retrieval and 50+ document ingestion are not completed.
Business agent is rule-based, not a full LLM ReAct agent.
Streaming endpoint currently demonstrates fixed messages rather than actual LLM token streaming.
Approval workflow uses in-memory storage.
Database API integration needs additional validation.
Production deployment, monitoring, role-based access control, and security hardening are still required.

⸻

19. Future Enhancements
Real customer data integration
Improved ML training and evaluation
Hybrid RAG with BM25 and vector search
Large-scale document ingestion
LLM-based ReAct business agent
Persistent approval workflow
Database-backed ticket management
Real-time LLM streaming
Role-based authentication
Automated testing
Docker deployment
Cloud deployment
Monitoring and logging

⸻

20. Project Conclusion
The Enterprise AI Customer Intelligence & Operations Platform demonstrates how multiple AI technologies can be integrated into a single application.
It combines Machine Learning, NLP, LLM integration, RAG, FastAPI, React, and database technologies to support customer intelligence, support operations, resume analysis, and business workflows.
The project provides a foundation for developing more advanced enterprise AI applications.

⸻

Project: Enterprise AI Customer Intelligence & Operations Platform
Backend: Python + FastAPI
Frontend: React.js + Vite
AI Integration: Scikit-learn + NLP + OpenRouter
Database: SQLite + SQLAlchemy