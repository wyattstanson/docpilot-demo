# Authentication

## Token Verification

Call `verify_token(token, user_id)` to validate a JWT. The `user_id` argument
must match the subject encoded in the token, otherwise verification fails.
