from fastapi import FastAPI
from .routes import router as api_router
from .db import close_mongo_connection as close_db

app_instance = FastAPI(
    title="User API",
    version="1.0.0",
)

app_instance.include_router(api_router, tags=["Users"], prefix="/users")

@app_instance.on_event("shutdown")
async def on_shutdown():
    close_db()

@app_instance.get("/", tags=["Root"])
async def root_endpoint():
    return {"message": "Welcome to the User API! by Caio Duque"}
