"""Chat completion endpoints."""

from fastapi import APIRouter

from app.providers.simulator import simulate_reply
from app.schemas.chat import ChatRequest, ChatResponse

router = APIRouter(tags=["chat"])


@router.post("/chat/completions", response_model=ChatResponse)
def create_chat_completion(request: ChatRequest) -> ChatResponse:
    reply = simulate_reply(request.messages)
    return ChatResponse(model="sim-fast", reply=reply)
