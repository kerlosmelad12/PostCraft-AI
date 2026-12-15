from sqlalchemy import (BigInteger,Column,DateTime,ForeignKey,String,Text,UniqueConstraint,func,CheckConstraint,Index)
from sqlalchemy.orm import relationship
from .Base import SQLAlchemyBase


class GeneratedPosts(SQLAlchemyBase):
    __tablename__ = "generatedposts"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    job_id = Column(
        BigInteger,
        ForeignKey("jobs.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    platform_id = Column(
        BigInteger,
        ForeignKey("platforms.id", ondelete="RESTRICT"),
        nullable=False,
        index=True,
    )
    content = Column(Text, nullable=False)
    status = Column(
        String(24),
        nullable=False,
        server_default="draft",  # 'draft', 'approved', 'regenerated'
    )
    model_used = Column(String(100), nullable=True)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(
        DateTime,
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    job = relationship("Jobs", back_populates="generated_posts")
    platform = relationship("Platforms", back_populates="generated_posts")

    __table_args__ = (
        UniqueConstraint("job_id", "platform_id", name="uq_generatedposts_job_platform"),
        CheckConstraint(
            "status IN ('draft','approved','regenerated')", name="chk_post_status"
        ),
        Index("ix_generatedposts_job_status", "job_id", "status"),

        
    )