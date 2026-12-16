from sqlalchemy import String
from sqlalchemy.orm import Mapped,mapped_column
from uuid import UUID
import uuid 
from app.database import Base


class UserORM(Base):
    __tablename__ = "users"
    user_id : Mapped[UUID] = mapped_column(primary_key=True,default=uuid.uuid4)
    username : Mapped[str] = mapped_column(String(20),unique=True)
    hashed_password : Mapped[str] = mapped_column(String)