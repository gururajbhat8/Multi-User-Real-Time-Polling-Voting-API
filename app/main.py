from fastapi import FastAPI
from app.routers import users, polls


app = FastAPI() 

app.include_router(users.router, prefix="/users", tags=["Users"])

app.include_router(polls.router, prefix="/polls", tags=["Polls"])

@app.get("/")
def root():
    return {"message": "Welcome to the Polling API"}