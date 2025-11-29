from jose import JWTError, jwt
from datetime import timedelta, datetime
from . import schemas, database, models
from fastapi import Depends, status, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from .config import settings

oauth2_scheme = OAuth2PasswordBearer(tokenUrl='login')

SECRET_KEY = settings.secret_key
ALGORITHM = settings.algorithm
ACCESS_TOKEN_EXPIRE_MINUTES = settings.access_token_expire_minutes

# def create_access_token(data: dict):``
#     to_encode = data.copy()

#     expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
#     to_encode.update({"exp":expire})

#     encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithms=ALGORITHM)

#     return encoded_jwt

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)  
    return encoded_jwt


def verify_access_token(token: str, credential_exception):

    try:
        token = token.strip()
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("user_id")
        if user_id is None:
            raise credential_exception
        return schemas.TokenData(id=user_id)
    except JWTError as e:
        print(f"JWT decode error: {e}")
        raise credential_exception 
 
def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(database.get_db)):

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail=f'Could not validate credentials',
        headers={"WWW-Authenticate": "Bearer"},
    )

    token = verify_access_token(token, credential_exception=credentials_exception)

    user = db.query(models.Users).filter(models.Users.id == token.id).first()

    return user





# from jose import JWTError, jwt
# from datetime import datetime, timedelta
# from fastapi import Depends, HTTPException, status
# from fastapi.security import OAuth2PasswordBearer
# from . import schemas

# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# SECRET_KEY = "mysupersupersecretkey0212202020mysecretkey"
# ALGORITHM = "HS256"
# ACCESS_TOKEN_EXPIRE_MINUTES = 30


# def create_access_token(data: dict) -> str:
#     """Generate JWT with expiration"""
#     to_encode = data.copy()
#     expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
#     to_encode.update({"exp": expire})

#     encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
#     return encoded_jwt


# def fix_jwt_padding(token: str) -> str:
#     """
#     Ensures each JWT part has proper Base64 padding.
#     This prevents 'invalid crypto padding' errors.
#     """
#     parts = token.split(".")
#     fixed_parts = []
#     for part in parts:
#         rem = len(part) % 4
#         if rem > 0:
#             part += "=" * (4 - rem)
#         fixed_parts.append(part)
#     return ".".join(fixed_parts)


# def verify_access_token(token: str) -> schemas.TokenData:
#     """Decode JWT safely, raising HTTPException if invalid"""
#     credentials_exception = HTTPException(
#         status_code=status.HTTP_401_UNAUTHORIZED,
#         detail="Could not validate credentials",
#         headers={"WWW-Authenticate": "Bearer"},
#     )

#     try:
#         token = token.strip()  # Remove accidental whitespace
#         token = fix_jwt_padding(token)  # Fix padding issues
#         payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

#         user_id = payload.get("user_id")
#         if user_id is None:
#             raise credentials_exception

#         return schemas.TokenData(id=user_id)

#     except JWTError as e:
#         print(f"JWT decode error: {e}")
#         raise credentials_exception


# def get_current_user(token: str = Depends(oauth2_scheme)) -> schemas.TokenData:
#     """FastAPI dependency to get current user"""
#     print(f"Token received: {token!r}")  # Debug: see exactly what is received
#     return verify_access_token(token)