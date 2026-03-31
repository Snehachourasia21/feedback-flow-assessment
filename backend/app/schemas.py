from pydantic import BaseModel, ConfigDict, Field
from typing import Optional
from datetime import datetime

class FeedbackCreate(BaseModel):
    text: str = Field(..., min_length=10, max_length=1000, description="The customer feedback text")

class FeedbackUpdateStatus(BaseModel):
    status: str = Field(..., description="The new status of the feedback")

class FeedbackResponse(BaseModel):
    id: int
    text: str
    category: str
    sentiment: str
    status: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
