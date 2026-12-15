from sqlalchemy import BigInteger, Boolean, Column, Integer, String
from sqlalchemy.orm import relationship
from .Base import SQLAlchemyBase


class Platforms(SQLAlchemyBase):
    __tablename__ = "platforms"

    id = Column(BigInteger, primary_key=True, autoincrement=True)
    slug = Column(String(32), nullable=False, unique=True)  
    name = Column(String(64), nullable=False)
    max_chars = Column(Integer, nullable=True)
    is_active = Column(Boolean, nullable=False, server_default="true")

    generated_posts = relationship("GeneratedPosts", back_populates="platform")