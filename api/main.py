from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import webhooks

app = FastAPI(
    title="DocPulse API",
    description="Backend service for DocPulse SaaS",
    version="1.0.0",
)

# CORS middleware for Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(webhooks.router, prefix="/api/webhooks")

@app.get("/")
async def root():
    return {"status": "ok", "service": "DocPulse API"}
