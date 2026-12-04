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

@app.get("/orders")
def list_orders():
    """List recent orders"""
    return {
        "orders": [
            {"id":1,"items":"butter chiken"},
             {"id":2,"items":" chiken"},
              {"id":3,"items":"butter "}
        ]
    }

@app.get("/orders/status")
def order_status():
    """Get order status"""
    return {
        "total_today": 23334,
        "top_city" : "Hyd"
    }

@app.get("/debug/request-info")
async def request_info(request : Request):
    """Inspect the raw object """
    return {
        "method": request.method,
        "url": str(request.url),
        "headers": dict(request.headers),
        "path_params": request.path_params,
        "query_params": dict(request.query_params)
    }

@app.get(
    "/orders/activat",
    summary="Get active order",
    description =(
        "retunr all order"
    ),
    tags=["orders","monry"],
    response_description="List of active object",
    deprecated=False
)
def get_active_order():
    """ This doc string also apprea"""
    return {
        "active_orders" : [
            {"id":1,"items":"butter chiken"},
                         {"id":2,"items":" chiken"},
                          {"id":3,"items":"butter "}
        ]
    }