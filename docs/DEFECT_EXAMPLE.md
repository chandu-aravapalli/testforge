# Example Defect Report

## Title
Authenticated user can retrieve another user's profile

## Severity
High

## Preconditions
Two registered users exist.

## Steps
1. Login as User A.
2. Capture User A's bearer token.
3. Send GET `/api/users/<USER_B_ID>` using User A's token.
4. Observe response.

## Expected
HTTP 403 Forbidden.

## Actual
If authorization ownership checks are missing, the API may return User B's profile.

## Automated Regression
`tests/security/test_authorization.py::test_user_cannot_access_other_user_profile`

This test prevents recurrence after the authorization defect is fixed.
