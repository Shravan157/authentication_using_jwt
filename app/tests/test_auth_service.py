from app.services.auth_service import hash_password,verify_password,generate_auth_token,decode_access_token


def test_hash_password():
    """ The hash_password function must not return the plain (same) password """
    plain_password = "test-plain-password"
    assert hash_password(plain_password) != plain_password


def test_verify_password_accepts_correct_password():
    """ The verify_password accepts the correct password """
    plain_password = "test-plain-password"
    assert verify_password(plain_password,hash_password(plain_password)) is True

def test_verify_password_rejects_wrong_password():
    """ The verify_password rejects the wrong password """
    assert verify_password("test-plain-password",hashed_password=hash_password("test-plain-incorrect")) is False


def test_generate_auth_token():
    """ Test whether the generate_auth_token contains or stores the username"""
    token = generate_auth_token(username="shravan")
    assert decode_access_token(token) == "shravan"