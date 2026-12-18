from app.config import TEST_DATABASE_URL
from sqlalchemy import create_engine
from app.database import Base,get_db
from sqlalchemy.orm import Session
import pytest
from app.main import app
from fastapi.testclient import TestClient

test_engine = create_engine(
    url=TEST_DATABASE_URL
)

@pytest.fixture(scope="session",autouse=True)
def create_schema_once():
    Base.metadata.create_all(bind=test_engine)
    yield 
    Base.metadata.drop_all(bind=test_engine)
    
    
@pytest.fixture
def db_session():
    connection = test_engine.connect()
    transaction = connection.begin()
    
    db_session = Session(
        bind=connection,
        join_transaction_mode="create_savepoint"
    )
    
    yield db_session 
    
    db_session.close()
    transaction.rollback()
    connection.close()
    
@pytest.fixture
def client(db_session):
    app.dependency_overrides[get_db] = lambda : db_session
    client = TestClient(app)
    yield client 
    app.dependency_overrides.clear()
    

## This approach is for the schema reset 
# import pytest
# from sqlalchemy import create_engine
# from app.database import Base,get_db
# from app.config import TEST_DATABASE_URL
# from sqlalchemy.orm import sessionmaker
# from app.main import app
# from fastapi.testclient import TestClient

# test_engine = create_engine(
#     url=TEST_DATABASE_URL
# )

# TestSessionLocal = sessionmaker(
#     autoflush=False,autocommit=False,bind=test_engine
# )

# @pytest.fixture(scope='function')
# def db_session():
#     Base.metadata.create_all(bind=test_engine)
#     db_session = TestSessionLocal()
#     yield db_session
#     db_session.close()
#     Base.metadata.drop_all(bind=test_engine)
    
# @pytest.fixture
# def client(db_session):
#     app.dependency_overrides[get_db] = lambda : db_session
#     client = TestClient(app=app)
#     yield client 
#     app.dependency_overrides.clear()
