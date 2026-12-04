from fastapi import FastAPI
from fastapi import Request
import uvicorn

app = FastAPI(
    title="Swiggy Order Service",
    description=(
        "Internal API FOR MANAGE"
    ),
    version="1.1",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

@app.get("/")
def read_root():
    """Root endpoint - health check"""
    # FastAPI convert tthis dict into JSON
    return {"Message: welcome to swiggy", "status:health"}

@app.get("/about")
def about():
    """return api metadata"""
    return {
        "service: order-service",
        "team: backend",
    }