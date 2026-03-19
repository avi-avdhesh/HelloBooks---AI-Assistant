import app.config
from fastapi import FastAPI
from app.api.routes import router


app = FastAPI(title="Hellobooks AI Assistant")

app.include_router(router)