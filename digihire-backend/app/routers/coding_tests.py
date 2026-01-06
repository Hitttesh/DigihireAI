from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import UUID

from app.db.database import get_db
from app.models.coding_test import CodingTest
from app.schemas.coding_test import (
    CodingTestCreate,
    AddCodingQuestionsPayload,
    AddMCQQuestionIdsPayload
)

router = APIRouter(prefix="/coding/tests", tags=["Coding Tests"])


# ================= CREATE TEST =================
@router.post("/")
def create_test(payload: CodingTestCreate, db: Session = Depends(get_db)):
    test = CodingTest(
        title=payload.title,
        job_role=payload.job_role,
        duration_minutes=payload.duration_minutes
    )
    db.add(test)
    db.commit()
    db.refresh(test)
    return test


# ================= LIST TESTS =================
@router.get("/")
def list_tests(db: Session = Depends(get_db)):
    return db.query(CodingTest).order_by(CodingTest.created_at.desc()).all()


# ================= GET SINGLE TEST =================
@router.get("/{test_id}")
def get_test(test_id: UUID, db: Session = Depends(get_db)):
    test = db.query(CodingTest).filter(CodingTest.id == test_id).first()
    if not test:
        raise HTTPException(status_code=404, detail="Test not found")
    return test


# ================= UPDATE CODING QUESTIONS (IDs) =================
@router.put("/{test_id}/coding-questions")
def update_coding_questions(
    test_id: UUID,
    payload: AddCodingQuestionsPayload,
    db: Session = Depends(get_db)
):
    test = db.query(CodingTest).filter(CodingTest.id == test_id).first()
    if not test:
        raise HTTPException(status_code=404, detail="Test not found")

    test.coding_question_ids = payload.coding_question_ids
    db.commit()

    return {
        "message": "Coding questions updated",
        "total": len(test.coding_question_ids)
    }


# ================= UPDATE MCQ QUESTIONS (IDs ONLY) =================
@router.put("/{test_id}/mcq-questions")
def update_mcq_questions(
    test_id: UUID,
    payload: AddMCQQuestionIdsPayload,
    db: Session = Depends(get_db)
):
    test = db.query(CodingTest).filter(CodingTest.id == test_id).first()
    if not test:
        raise HTTPException(status_code=404, detail="Test not found")

    test.mcq_question_ids = [str(qid) for qid in payload.mcq_question_ids]
    db.commit()

    return {
        "message": "MCQ questions updated",
        "total": len(test.mcq_question_ids)
    }
