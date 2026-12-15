from .Base import SQLAlchemyBase
from sqlalchemy import Column, Integer, DateTime, func, String, ForeignKey,BigInteger,Text
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from sqlalchemy import Index
import uuid


class GeneratedPosts(SQLAlchemyBase):

    __tablename__="generatedposts"

    id= Column(BigInteger, primary_key=True) 
    content = Column(Text, nullable=False)
    status = Column( String(24), nullable=False, server_default="draft")
    model_used = Column(String(100),nullable=True)
    created_at = Column(
        nullable=False, server_default=func.now()
    )
    updated_at = Column(
        nullable=False, server_default=func.now(), onupdate=func.now()
    )




