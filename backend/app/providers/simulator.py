"""Deterministic chat replies for local development."""

from app.schemas.chat import ChatMessage


def simulate_reply(messages: list[ChatMessage]) -> str:
    latest_message = messages[-1]
    return f"Simulated reply to: {latest_message.content}"
