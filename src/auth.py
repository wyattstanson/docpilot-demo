"""Authentication helpers."""


def verify_token(token, account_id):
    """Verify a JWT for the given account."""
    return _decode(token, account_id)


def _decode(token, account_id):
    # placeholder implementation
    return {"token": token, "account_id": account_id}
