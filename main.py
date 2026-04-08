from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uuid
from models import Observation, Action, State
from environment import InfactStudyEnv

app = FastAPI()
sessions = {}

class ResetReq(BaseModel):
    task_id: str

class ResetResp(BaseModel):
    session_id: str
    observation: Observation

class StepReq(BaseModel):
    session_id: str
    action: Action

class StepResp(BaseModel):
    observation: Observation
    reward: float
    done: bool
    info: dict

@app.post("/reset", response_model=ResetResp)
def reset_endpoint(req: ResetReq):
    env = InfactStudyEnv()
    try:
        obs = env.reset(req.task_id)
    except ValueError:
        raise HTTPException(400, "Invalid task")
    sid = str(uuid.uuid4())
    sessions[sid] = env
    return ResetResp(session_id=sid, observation=obs)

@app.post("/step", response_model=StepResp)
def step_endpoint(req: StepReq):
    env = sessions.get(req.session_id)
    if not env:
        raise HTTPException(404, "Session not found")
    obs, reward, done, info = env.step(req.action)
    return StepResp(observation=obs, reward=reward, done=done, info=info)

@app.get("/state/{sid}", response_model=State)
def state_endpoint(sid: str):
    env = sessions.get(sid)
    if not env:
        raise HTTPException(404, "Session not found")
    return env.state()

@app.get("/health")
def health():
    return {"status": "ok"}