from app.config import TEST_DATABASE_URL
from sqlalchemy import create_engine
from app.database import Base,get_db
from sqlalchemy.orm import sessionmaker
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.models.users import UserORM

test_engine = create_engine(
    url=TEST_DATABASE_URL,
)

TestSessionLocal = sessionmaker(
    bind=test_engine,
    join_transaction_mode = "create_savepoint"
)

@pytest.fixture(scope="session",autouse=True)
def create_table():
    Base.metadata.create_all(bind=test_engine)
    yield
    test_engine.dispose()

@pytest.fixture
def db_session():
    connection = test_engine.connect()
    transaction = connection.begin()

    db_session = TestSessionLocal(bind=connection)
    yield db_session

    transaction.rollback()
    connection.close()


@pytest.fixture
def client(db_session):
    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        app.dependency_overrides.pop(get_db, None)