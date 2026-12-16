import os 
from dotenv import load_dotenv


load_dotenv()


DATABASE_URL = os.getenv("DATABASE_URL")
EXPIRE_TIME = float(os.getenv('EXPIRE_TIME'))
ALGORITHM= os.getenv('ALGORITHM')
SECRET_KEY=os.getenv('SECRET_KEY')