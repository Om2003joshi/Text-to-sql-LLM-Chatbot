from fastapi import FastAPI

from app.api.routes import router

app = FastAPI(
    title="LLM Powered SQL Agent",
    version="1.0.0"
)

app.include_router(router)


@app.get("/")
def root():
    return {
        "message": "LLM Powered SQL Agent is running 🚀"
    }