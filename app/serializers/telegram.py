from typing import Any

from pydantic import BaseModel


class Telegram(BaseModel):
    chat_id: int
    task: dict[str, Any]
