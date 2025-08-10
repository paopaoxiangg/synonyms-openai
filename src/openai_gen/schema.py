from pydantic import BaseModel
from typing import List

class OpenAICreate(BaseModel):
    job_input: str

class OpenAIResponse(BaseModel):
    synonyms: List[str]
