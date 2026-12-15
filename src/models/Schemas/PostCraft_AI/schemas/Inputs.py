from .Base import SQLAlchemyBase
from sqlalchemy import Column, Integer, DateTime, func, String, ForeignKey,Text,BigInteger
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from sqlalchemy import Index
import uuid


class Inputs(SQLAlchemyBase):

    __tablename__="inputs"

    id = Column(BigInteger,autoincrement=True, primary_key=True)
    
    input_type = Column(String(16), nullable=False)
    source_url = Column(Text,nullable=True)
    input_hash = Column(String(128), nullable=False)
    file_path = Column(Text,nullable=True)
    raw_content = Column(Text)
    created_at = Column( DateTime , nullable=False, server_default=func.now())




