"""Shared pytest fixtures."""

import pytest

from utils.api_client import ApiClient


@pytest.fixture(scope="session")
def api() -> ApiClient:
    """Session-scoped API client — one connection pool for the whole run."""
    client = ApiClient()
    yield client
    client.session.close()


@pytest.fixture()
def new_post_payload() -> dict:
    return {
        "title": "Structured test data lives in fixtures",
        "body": "Fixtures keep specs declarative and data changes in one place.",
        "userId": 1,
    }
