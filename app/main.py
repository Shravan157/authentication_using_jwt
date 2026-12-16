from fastapi import FastAPI
from app.routes import auth,generals,users
from app.database import engine,Base

Base.metadata.create_all(bind=engine)


app = FastAPI()

app.include_router(generals.router)
app.include_router(auth.router)
app.include_router(users.router)