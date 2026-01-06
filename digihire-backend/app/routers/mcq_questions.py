from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.mcq_question import MCQQuestion
from app.schemas.mcq_question import MCQQuestionCreate

router = APIRouter(prefix="/mcq/questions", tags=["MCQ Library"])


# ================= LIST MCQs =================
@router.get("/")
def list_mcqs(db: Session = Depends(get_db)):
    return db.query(MCQQuestion).order_by(MCQQuestion.created_at.desc()).all()


# ================= CREATE MCQ =================
@router.post("/")
def create_mcq(payload: MCQQuestionCreate, db: Session = Depends(get_db)):
    mcq = MCQQuestion(
        question=payload.question,
        options=payload.options,
        correct_index=payload.correct_index,
        difficulty=payload.difficulty,
    )
    db.add(mcq)
    db.commit()
    db.refresh(mcq)
    return mcq
