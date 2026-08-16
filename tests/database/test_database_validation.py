import os
import pytest
import psycopg
import requests

@pytest.mark.database
@pytest.mark.regression
def test_registered_user_is_persisted(base_url, registered_user):
    db_url = os.getenv(
        "TEST_DATABASE_URL",
        "postgresql://postgres:postgres@localhost:5432/testforge"
    )

    with psycopg.connect(db_url) as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT email, role FROM users WHERE id = %s",
                (registered_user["id"],)
            )
            row = cur.fetchone()

    assert row is not None
    assert row[0] == registered_user["email"]
    assert row[1] == "user"
