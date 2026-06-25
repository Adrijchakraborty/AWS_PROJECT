from pydantic import BaseModel
from typing import List


class ActionItem(BaseModel):
    owner: str
    task: str
    deadline: str


class MeetingAnalysis(BaseModel):
    summary: str
    key_points: List[str]
    action_items: List[ActionItem]
    decisions: List[str]
    risks: List[str]