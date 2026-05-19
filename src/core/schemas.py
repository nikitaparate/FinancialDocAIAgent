from pydantic import BaseModel
from typing import Optional, List
from enum import Enum

class QueryStatus(str, Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    AWAITING_REVIEW = "awaiting_review"
    COMPLETED = "completed"
    FAILED = "failed"

class QueryRequest(BaseModel):
    query: str
    conversation_id: Optional[str] = None
    
class DocumentChunk(BaseModel):
    content: str
    source: str
    score: float

class QueryResponse(BaseModel):
    job_id: str
    status: QueryStatus
    answer: Optional[str] = None
    citations: Optional[List[DocumentChunk]] = None
    confidence: Optional[float] = None
    message: Optional[str] = None