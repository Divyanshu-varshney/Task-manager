from pymongo import MongoClient
import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

MONGO_DB_NAME = "task_manager"
MONGO_URI = "mongodb://localhost:27017/"
client = MongoClient(MONGO_URI)
logger.info("Connected to MongoDB")
db = client[MONGO_DB_NAME]
logger.info("Database created")

users_collection = db["users"]
logger.info("Users collection created")
tasks_collection = db["tasks"]
logger.info("Tasks collection created")