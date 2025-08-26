from datetime import datetime, timedelta
from jose import jwt
from passlib.context import CryptContext
import os

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
SECRET = os.getenv("JWT_SECRET","change_me")
ALG = os.getenv("JWT_ALG","HS256")
EXPIRE_MIN = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES","60"))

def hash_password(p:str)->str:
    return pwd_context.hash(p)

def verify_password(p:str, h:str)->bool:
    return pwd_context.verify(p,h)

def create_token(sub:str, roles:list[str]):
    payload = {"sub": sub, "roles": roles, "exp": datetime.utcnow()+timedelta(minutes=EXPIRE_MIN)}
    return jwt.encode(payload, SECRET, algorithm=ALG)
