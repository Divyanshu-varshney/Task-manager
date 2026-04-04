import redis
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

REDIS_HOST = "localhost"
REDIS_PORT = 6379
REDIS_DB = 0

redis_client = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, db=REDIS_DB)
try:
    redis_client.ping()
    logger.info("Redis connected successfully")
except redis.ConnectionError:
    logger.error("Redis connection failed")