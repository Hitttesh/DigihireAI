# digihire-backend/app/schemas/coding_test.py

from pydantic import BaseModel
from typing import List, Optional
from uuid import UUID


# ================= CREATE TEST =================
class CodingTestCreate(BaseModel):
    title: str
    job_role: Optional[str] = None
    duration_minutes: int = 30


# ================= ADD CODING QUESTIONS (IDs) =================
class AddCodingQuestionsPayload(BaseModel):
    coding_question_ids: List[UUID]


# ================= ADD MCQ QUESTIONS (IDs ONLY) =================
class AddMCQQuestionIdsPayload(BaseModel):
    mcq_question_ids: List[str]
