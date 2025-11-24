from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware # <--- NEW IMPORT
from pydantic import BaseModel
from app.agent import run_agent

app = FastAPI()

# --- SECURITY FIX: ALLOW REACT TO TALK TO PYTHON ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins (for development only)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Request(BaseModel):
    query: str

@app.post("/chat")
def chat_endpoint(request: Request):
    try:
        result = run_agent(request.query)
        return {"response": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
def read_root():
    return {"status": "Agent is running 🚀"}