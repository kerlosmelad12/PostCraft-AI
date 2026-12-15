from .Base import SQLAlchemyBase
from sqlalchemy import Column, Integer, DateTime, func, String, ForeignKey,Text,BigInteger
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from sqlalchemy import Index
import uuid


class Jobs(SQLAlchemyBase):

    __tablename__="jobs"
    id = Column(BigInteger,autoincrement=True, primary_key=True)
    input_id = Column( ForeignKey("user_inputs.id"), nullable=False, index=True )

    status = Column(
            String(24), nullable=False, server_default="processing", index=True
        )
    feedback_notes = Column(Text,nullable=True)
    error_message = Column(Text,nullable=True)
    created_at = Column( DateTime , nullable=False , server_default=func.now())
    updated_at = Column( DateTime,nullable=True, onupdate=func.now())
