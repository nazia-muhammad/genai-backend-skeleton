from fastapi import APIRouter
from pydantic import BaseModel, Field

from ..agent.knowledge import answer_question

router = APIRouter(prefix="/agent", tags=["agent"])


class AgentQuestion(BaseModel):
    question: str = Field(min_length=1, max_length=500)


@router.post("/ask")
def ask_agent(payload: AgentQuestion):
    return answer_question(payload.question)


from ..agent.rag import answer_with_rag


@router.post("/rag")
def ask_rag(payload: AgentQuestion):
    return answer_with_rag(payload.question)
