from typing import List, Optional
from pydantic import BaseModel

class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None
    context: Optional[dict] = None

class ChatResponse(BaseModel):
    message: str
    session_id: str
    actions: Optional[List[dict]] = None
    data: Optional[dict] = None
