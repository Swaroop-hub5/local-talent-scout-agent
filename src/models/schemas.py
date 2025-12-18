from pydantic import BaseModel, Field
from typing import List, Optional, Annotated
from langchain_core.messages import AnyMessage
from langgraph.graph.message import add_messages

class Creator(BaseModel):
    """Represents a single influencer profile."""
    id: str
    name: str
    handle: str
    platform: str
    bio: str
    primary_category: str
    follower_count: int
    engagement_rate: float

class SearchResult(BaseModel):
    """A creator returned from vector search with a relevance score."""
    creator: Creator
    score: float = Field(..., description="Cosine similarity score (0-1)")

class AgentState(BaseModel):
    """
    The 'Memory' of the agent.
    We use 'Annotated[List[AnyMessage], add_messages]' so that LangGraph 
    knows to APPEND new messages to this list instead of overwriting it.
    """
    # FIX: Change List[str] to Annotated[List[AnyMessage], add_messages]
    messages: Annotated[List[AnyMessage], add_messages] 
    query: str = ""
    candidates: List[SearchResult] = []
    final_response: Optional[str] = None
    
    # Allow Pydantic to accept custom types like HumanMessage
    class Config:
        arbitrary_types_allowed = True