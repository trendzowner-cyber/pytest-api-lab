"""Contract tests — fail loudly when the response shape changes."""

import pytest
from jsonschema import validate

from schemas.contracts import POST_SCHEMA, USER_SCHEMA

pytestmark = pytest.mark.schema


@pytest.mark.smoke
def test_user_response_matches_contract(api):
    validate(instance=api.get_json("/users/1"), schema=USER_SCHEMA)


@pytest.mark.regression
def test_every_seeded_user_matches_contract(api):
    """Contract sweep: if the backend changes shape for ANY user, this catches it."""
    for user in api.get_json("/users"):
        validate(instance=user, schema=USER_SCHEMA)


def test_post_response_matches_contract(api):
    validate(instance=api.get_json("/posts/1"), schema=POST_SCHEMA)


@pytest.mark.regression
@pytest.mark.parametrize("post_id", [1, 50, 100])
def test_sampled_posts_match_contract(api, post_id):
    validate(instance=api.get_json(f"/posts/{post_id}"), schema=POST_SCHEMA)
