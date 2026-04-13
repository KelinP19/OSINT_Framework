from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from pydantic import BaseModel
from .modules.username_checker import search_username
from .modules.email_checker import check_email
from .modules.breach_checker import check_breaches
from .modules.phone_checker import check_phone
from .modules.name_checker import check_name

# Load environment variables
load_dotenv()

app = FastAPI(title="People OSINT Framework API", version="1.0.0")

# Allow requests from the frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TargetRequest(BaseModel):
    target: str

@app.get("/")
def root():
    return {"status": "People OSINT Backend is running"}

@app.post("/api/osint/username")
async def api_username(req: TargetRequest):
    results = await search_username(req.target)
    return {"module": "username", "results": results}

@app.post("/api/osint/email")
async def api_email(req: TargetRequest):
    results = await check_email(req.target)
    return {"module": "email", "results": results}

@app.post("/api/osint/breach")
async def api_breach(req: TargetRequest):
    results = await check_breaches(req.target)
    return {"module": "breach", "results": results}

@app.post("/api/osint/phone")
async def api_phone(req: TargetRequest):
    results = await check_phone(req.target)
    return {"module": "phone", "results": results}

@app.post("/api/osint/name")
async def api_name(req: TargetRequest):
    results = await check_name(req.target)
    return {"module": "name", "results": results}

