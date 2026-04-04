from passlib.context import CryptContext
from jose import jwt, JWTError
from datetime import timedelta, datetime
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials   
from fastapi import HTTPException, Depends
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

SECRET_KEY = "secret123"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 5
crypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
security = HTTPBearer()

def hash_password(password: str) -> str:
    logger.info("Password hash requested")
    return crypt_context.hash(password)

def verify_password(password: str, hashed_password: str) -> bool:
    logger.info("Password verification attempted")
    return crypt_context.verify(password, hashed_password)

def create_access_token(data: dict) -> str:
    sub = data.get("sub")
    logger.info("Creating access token for subject=%s", sub if sub else "(none)")
    expires_delta = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    data.update({"exp": expires_delta})
    encoded_jwt = jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)
    logger.info("Access token issued")
    return encoded_jwt
    
def verify_token(token: HTTPAuthorizationCredentials = Depends(security)) -> dict:
        try:
            payload = jwt.decode(token.credentials, SECRET_KEY, algorithms=[ALGORITHM])
            return payload
        except JWTError:
            logger.error("Invalid token")
            raise HTTPException(status_code=401, detail="Invalid token")  
