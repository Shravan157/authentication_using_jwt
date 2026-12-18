from app.services.user_service import (
    get_user_by_username,
    user_create,
    authenticate_user,
)
from app.tests.conftest import db_session


def test_user_create_saves_user(db_session):
    user_details = {"username": "Shravan", "password": "password15822220"}
    user_create(user_details, db_session)
    user = get_user_by_username(user_details["username"], db_session)
    assert user is not None
    assert user.username == "Shravan"
    assert user.hashed_password != "password15822220"


def test_authenticate_user_accepts_correct_password(db_session):
    user_create({"username": "Shravan", "password": "password15822220"}, db_session)

    user = authenticate_user("Shravan","password15822220",db_session)
    assert user is not None
    assert user.username == "Shravan"

def test_authenticate_user_rejects_incorrect_password(db_session):
    user_create({"username": "Shravan", "password": "password15822220"}, db_session)

    user = authenticate_user("Shravan","password1580",db_session)
    assert user is  None