from fastapi import FastAPI
from talentforge.api.routes.healthy import router as health_router
from talentforge.api.routes.chat import router as chat_router
from talentforge.api.routes.resume import router as resume_router
from talentforge.api.routes.policy import router as policy_router

app = FastAPI(
    title="TalentForge AI",
    version="1.0"
)

app.include_router(health_router)
app.include_router(chat_router)
app.include_router(resume_router)
app.include_router(policy_router)

@app.get("/")
def home():
    return {
        "message": "TalentForge AI running"
    }