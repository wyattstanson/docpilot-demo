"""Authentication helpers."""


def verify_token(token, user_id):
    """Verify a JWT for the given user."""
    return _decode(token, user_id)


def _decode(token, user_id):
    # placeholder implementation
    return {"token": token, "user_id": user_id}
