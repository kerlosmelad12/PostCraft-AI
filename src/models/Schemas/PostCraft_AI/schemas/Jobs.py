from sqlalchemy import BigInteger, Column, DateTime, ForeignKey, String, Text, func,CheckConstraint,Index
from sqlalchemy.orm import relationship
from .Base import SQLAlchemyBase


class Jobs(SQLAlchemyBase):
    __tablename__ = "jobs"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    input_id = Column(
        BigInteger,
        ForeignKey("inputs.id", ondelete="CASCADE"),  # Delete the input row if CASCADE
        nullable=False,
        unique=True,  
        index=True,
    )
    status = Column(
        String(24),
        nullable=False,
        server_default="processing",  # 'processing', 'awaiting_feedback', 'completed', 'failed'
        index=True,
    )
    feedback_notes = Column(Text, nullable=True)
    error_message = Column(Text, nullable=True)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    source_input = relationship("Inputs", back_populates="job")
    generated_posts = relationship(
        "GeneratedPosts",
        back_populates="job",
        cascade="all, delete-orphan",
    )


    __table_args__ = (
        CheckConstraint(
            "status IN ('processing','awaiting_feedback','completed','failed')",
            name="chk_job_status",
        ),
        Index("ix_job_status", "status"),
        Index("ix_job_input_id", "input_id"),

    )
