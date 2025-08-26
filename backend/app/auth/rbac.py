from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import jwt, JWTError
import os

bearer = HTTPBearer()
SECRET = os.getenv("JWT_SECRET","change_me")
ALG = os.getenv("JWT_ALG","HS256")

def require_role(*allowed):
    def wrapper(creds: HTTPAuthorizationCredentials = Depends(bearer)):
        try:
            payload = jwt.decode(creds.credentials, SECRET, algorithms=[ALG])
            roles = payload.get("roles",[])
            if not any(r in roles for r in allowed):
                raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Insufficient role")
            return payload
        except JWTError:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    return wrapper
