from pydantic import BaseModel
from typing import List

class ChatMessage(BaseModel):
    Message: str