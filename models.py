from pydantic import BaseModel
from typing import Optional

class Observation(BaseModel):
    task_id: str
    question: str
    subject: str
    context: Optional[str] = None

class Action(BaseModel):
    answer: str

class Reward(BaseModel):
    value: float

class State(BaseModel):
    task_id: str
    step_count: int
    done: bool
    last_reward: Optional[float] = None