
from sqlalchemy import Column, Integer, Text
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class OCRResult(Base):
    __tablename__ = "results"
    id = Column(Integer, primary_key=True)
    text = Column(Text)
