from sqlalchemy.orm import Session
from app.models.users import UserORM
from app.services import auth_service

def get_user_by_username(username:str,db:Session):
    return db.query(UserORM).filter(UserORM.username == username).first()


def user_create(user_details:dict,db:Session):
    user = UserORM(username=user_details['username'],hashed_password=auth_service.hash_password(user_details['password']))
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def authenticate_user(username:str,password:str,db:Session):
    user = get_user_by_username(username,db=db)
    if user and auth_service.verify_password(password=password,hashed_password=user.hashed_password):
        return user
    return None
    