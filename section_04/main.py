from contextlib import asynccontextmanager
from fastapi import FastAPI
from database import create_tables
from routes.reviews import router as review_router


@asynccontextmanager
async def lifespan(app:FastAPI):
    print("Lifespan created")
    create_tables()
    print("Database table created")
    yield
    # shutdown cleanup here
    print("shutting down the app")



app= FastAPI(
    title="Rangmanch",
    lifespan=lifespan
)


app.include_router(review_router)

@app.get("/")
def root():
    return {"Message": "welcome to rangmanch review API"}