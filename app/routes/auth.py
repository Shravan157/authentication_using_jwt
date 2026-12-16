from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.users import UserCreate,UserResponse,Token
from app.services.user_service import get_user_by_username,user_create,authenticate_user
from app.services.auth_service import generate_auth_token
from fastapi.security.oauth2 import OAuth2PasswordRequestForm


router = APIRouter(
    tags=['Auth Endpoints'],
    prefix="/auth"
)


@router.post("/register",response_model=UserResponse,status_code=201)
def register(user_details:UserCreate,db:Session=Depends(get_db)):
    user = user_details.model_dump()
    if get_user_by_username(user["username"],db):
        raise HTTPException(status_code=409,detail="User with the same username already exists")
    return user_create(user_details=user,db=db)


@router.post("/login",response_model=Token)
def login(user_credentials = Depends(OAuth2PasswordRequestForm),db:Session=Depends(get_db)):
    if not authenticate_user(user_credentials.username,user_credentials.password,db):
        raise HTTPException(status_code=401,detail="incorrect username or password")
    token = generate_auth_token(username=user_credentials.username)
    return {'access_token':token,'token_type':"bearer"}