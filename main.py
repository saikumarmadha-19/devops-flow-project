from fastapi import FastAPI
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI()

Instrumentator().instrument(app).expose(app)

@app.get("/")
def read_root():
    return {"message": "Hello from DevOps flow Level 2!", "version": "2.0.0"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
