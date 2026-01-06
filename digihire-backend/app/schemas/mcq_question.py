from pydantic import BaseModel
from typing import List
from uuid import UUID


class MCQQuestionCreate(BaseModel):
    question: str
    options: List[str]
    correct_index: int
    difficulty: str = "Medium"


class MCQQuestionOut(MCQQuestionCreate):
    id: UUID
