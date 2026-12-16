from pydantic import BaseModel,ConfigDict,Field
from uuid import UUID

class UserCreate(BaseModel):
    username : str = Field(min_length=2,max_length=20)
    password : str = Field(min_length=8,max_length=40)


class UserResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    user_id : UUID 
    username : str 
    
    
class Token(BaseModel):
    access_token : str 
    token_type : str 