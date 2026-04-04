from fastapi import FastAPI
import uvicorn
import logging
from app import routes
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()
app.include_router(routes.router)

@app.get("/")
def read_root():
    logger.info("Task Manager API running")
    return {"message": "Task Manager API running"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)