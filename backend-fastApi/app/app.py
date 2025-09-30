from fastapi import FastAPI
from app.routes import hello

app = FastAPI(title="My API", version="1.0.0")

# daftar route
app.include_router(hello.router, prefix="/api/v1")

@app.get("/health")
def health_check():
    return {"status": "ok"}