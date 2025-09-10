import uvicorn
from fastapi import FastAPI

from src.user.api.v1.user import v1_router

app = FastAPI()
app.include_router(v1_router)


if __name__ == "__main__":
    uvicorn.run(app=app)
