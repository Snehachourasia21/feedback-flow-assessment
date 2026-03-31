from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.sql import func
from app.database import Base

class Feedback(Base):
    __tablename__ = "feedbacks"

    id = Column(Integer, primary_key=True, index=True)
    text = Column(Text, nullable=False)
    category = Column(String(50), nullable=False, default="Uncategorized")
    sentiment = Column(String(20), nullable=False, default="Neutral")
    status = Column(String(20), nullable=False, default="New")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
