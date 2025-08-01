from pydantic import BaseModel, Field
from typing import List

class snonyminput(BaseModel):
    """
    Input schema for synonym generation.
    Attributes:
        text (str): The input text for which synonyms are to be generated.
    """
    inputjob: str = Field(..., description="The job title for which synonyms are to be generated.")
    max_synonyms: int = Field(6, description="Maximum number of synonyms to generate.")
