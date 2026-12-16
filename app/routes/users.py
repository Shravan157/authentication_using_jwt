from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from fastapi.security.oauth2 import OAuth2PasswordBearer
from app.schemas.users import UserResponse
from app.services.auth_service import decode_access_token
from app.services.user_service import get_user_by_username

router = APIRouter(
    tags=['user endpoints'],
    prefix="/users"
)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

@router.get("/me",response_model=UserResponse)
def fetch_current_user(token:str=Depends(oauth2_scheme),db:Session=Depends(get_db)):
    username = decode_access_token(token)
    if not username:
        raise HTTPException(status_code=401,detail="invalid or expired token")
    user = get_user_by_username(username,db)
    if not user:
        raise HTTPException(status_code=404,detail="user not found")
    return user
