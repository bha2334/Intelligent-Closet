from pydantic import BaseModel
from typing import List


class Color(BaseModel):
    name: str
    rgb: List[int]


class AnalyzeResponse(BaseModel):
    color: Color

    pattern: str
    pattern_confidence: float

    type: str
    category: str
    type_confidence: float