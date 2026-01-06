import uuid
from sqlalchemy import Column, String, Integer, TIMESTAMP
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.sql import func
from app.db.database import Base


class CodingTest(Base):
    __tablename__ = "coding_tests"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    title = Column(String, nullable=False)
    job_role = Column(String(100), nullable=True)

    # ✅ Question references ONLY (like iMocha)
    coding_question_ids = Column(JSONB, default=list)
    mcq_question_ids = Column(JSONB, default=list)

    duration_minutes = Column(Integer, default=30)

    invites = Column(Integer, default=0)
    reports = Column(Integer, default=0)

    status = Column(String(20), default="Draft")

    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
    updated_at = Column(
        TIMESTAMP(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )
