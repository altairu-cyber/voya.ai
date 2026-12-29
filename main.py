import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
from google import genai

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

GEMINI_KEY = os.getenv("GEMINI_API_KEY", "").strip()

class AIRequest(BaseModel):
    prompt: str

@app.post("/api/ai")
async def ask_ai(req: AIRequest):
    if not GEMINI_KEY:
        raise HTTPException(status_code=500, detail="GEMINI_API_KEY не задан на сервере")
    try:
        client = genai.Client(api_key=GEMINI_KEY)
        resp = client.models.generate_content(model="gemini-3.5-flash-lite", contents=req.prompt)
        return {"text": resp.text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
async def root():
    return FileResponse("index.html")
