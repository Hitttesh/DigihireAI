from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.db.database import Base, engine
import app.models  # ✅ registers all SQLAlchemy models

# Routers
from app.routers import candidate, vendor, assessment
from app.routers import judge0
from app.routers import coding_questions
from app.routers import coding_execute
from app.routers import coding_tests
from app.routers import mcq_questions  # ✅ ADD THIS

app = FastAPI(title="DigiHire API")

# ================== DATABASE TABLE CREATION ==================
@app.on_event("startup")
def create_tables():
    print("🚀 Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✅ All tables created successfully")

# ================== CORS ==================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ================== ROUTERS ==================
app.include_router(candidate.router)
app.include_router(vendor.router)
app.include_router(assessment.router)

# Coding / Test flow
app.include_router(coding_questions.router)
app.include_router(coding_execute.router)
app.include_router(coding_tests.router)

# ✅ MCQ LIBRARY (CRITICAL)
app.include_router(mcq_questions.router)

# Judge0
app.include_router(judge0.router)

# ================== ROOT ==================
@app.get("/")
def root():
    return {"message": "DigiHire API Running"}
