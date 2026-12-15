from .Base import SQLAlchemyBase
from sqlalchemy import Column, Integer, DateTime, func, String, ForeignKey,Text,BigInteger,Boolean
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from sqlalchemy import Index
import uuid


class Platforms(SQLAlchemyBase):

    __tablename__ = "platforms"

    id = Column(BigInteger, primary_key=True)
    slug = Column(String(32), nullable=True, unique=True)
    name = Column(String(64), nullable=False)
    max_chars = Column(Integer)
    is_active = Column( Boolean, nullable=False, server_default="true")

