from sqlalchemy import BigInteger, Column, DateTime, Index, String, Text, func,CheckConstraint
from sqlalchemy.orm import relationship
from .Base import SQLAlchemyBase


class Inputs(SQLAlchemyBase):
    __tablename__ = "inputs"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    input_type = Column(String(16), nullable=False)  # 'text', 'url', 'audio'
    input_hash = Column(String(128), nullable=False)
    source_url = Column(Text, nullable=True)
    file_path = Column(Text, nullable=True)
    raw_content = Column(Text, nullable=True)
    processed_text = Column(Text, nullable=True)
    created_at = Column(DateTime, nullable=False, server_default=func.now())

    job = relationship("Jobs", back_populates="source_input", uselist=False)

    __table_args__ = (
        Index("ix_inputs_hash_type", "input_hash", "input_type"),
        CheckConstraint("input_type IN ('text','url','audio')", name="chk_input_type"),

    )