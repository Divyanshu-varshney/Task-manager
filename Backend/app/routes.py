from fastapi import APIRouter
from app.model import Task, User
from app.database import tasks_collection, users_collection
from app.auth import hash_password, verify_password, create_access_token
from fastapi import Depends
from app.redis import redis_client
from app.auth import verify_token
import json
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter()

@router.post("/task")
def create_task(task: Task, user: dict = Depends(verify_token)):
    task_dict = task.model_dump()
    tasks_collection.insert_one(task_dict)
    logger.info(f"Task created: {task_dict}")
    redis_client.delete("tasks")
    return {"message": "Task created"}    

@router.get("/tasks")
def get_tasks():
    cached_tasks = redis_client.get("tasks")
    if cached_tasks:
        return json.loads(cached_tasks)

    tasks_cursor = tasks_collection.find()
    tasks = list(tasks_cursor)
    for task in tasks:
        if "_id" in task:
            task["_id"] = str(task["_id"])
    logger.info(f"Tasks fetched: {tasks}")
    redis_client.set("tasks", json.dumps(tasks), ex=300)
    return {"tasks": tasks}

@router.post("/signup")
def signup(user: User):
    user_dict = user.model_dump()
    user_dict["password"] = hash_password(user_dict["password"])
    users_collection.insert_one(user_dict)
    logger.info("User created: email=%s", user_dict.get("email"))
    return {"message": "User created"}

@router.post("/login")
def login(user: User):
    db_user = users_collection.find_one({"email": user.email})
    if not db_user:
        logger.info(f"User not found: {user.email}")
        return {"error": "User not found"}
    if not verify_password(user.password, db_user["password"]):
        logger.info("Login failed: invalid credentials for email=%s", user.email)
        return {"error": "Invalid password"}
    access_token = create_access_token(data={"sub": user.email})
    return {"access_token": access_token}