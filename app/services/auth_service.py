import bcrypt
import jwt
from datetime import datetime,timezone,timedelta
from app.config import SECRET_KEY,ALGORITHM,EXPIRE_TIME

def hash_password(password:str) -> str:
    return bcrypt.hashpw(password=password.encode(),salt=bcrypt.gensalt()).decode()

def verify_password(password:str,hashed_password:str) -> bool:
    return bcrypt.checkpw(password.encode(),hashed_password.encode())


def generate_auth_token(username:str):
    expire = datetime.now(timezone.utc) + timedelta(minutes=EXPIRE_TIME)
    payload = {'sub':username,'exp':expire}
    return jwt.encode(payload=payload,key=SECRET_KEY,algorithm=ALGORITHM)

def decode_access_token(token:str) -> str:
    token = jwt.decode(jwt=token,key=SECRET_KEY,algorithms=[ALGORITHM])
    return token['sub']