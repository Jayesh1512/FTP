from fastapi import FastAPI
from routes import frontend, api
from config import SHARED_DIR

app = FastAPI()
app.include_router(frontend.router)
app.include_router(api.router)

if __name__ == "__main__":
    import uvicorn
    SHARED_DIR.mkdir(exist_ok=True)
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
