# Authentication

## Token Verification
Call `verify_token(token, account_id)` to validate a JWT. The `account_id` argument
must match the subject encoded in the token, otherwise verification fails.
