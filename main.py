from fastapi import FastAPI
from routes import router

app = FastAPI(title="ResumeForge AI")

app.include_router(router)


@app.get("/")
def root():
    return {"msg": "ResumeForge AI running"}
