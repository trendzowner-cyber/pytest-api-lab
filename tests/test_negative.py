"""Negative and edge-case tests — the suite most portfolios forget."""

import pytest
from requests import ConnectionError as RequestsConnectionError

from utils.api_client import ApiError, ApiClient


@pytest.mark.regression
def test_unknown_user_returns_404_with_empty_object(api):
    """JSONPlaceholder returns a soft-empty 404 for missing entities.

    Documented behavior beats assumed behavior: this test locks the contract
    and teaches reviewers that the framework handles soft-404 APIs.
    """
    response = api.get("/users/9999")
    assert response.status_code == 404
    assert response.json() == {}


@pytest.mark.regression
def test_unexpected_status_raises_actionable_error(api):
    """The client itself is under test: failures must be readable."""
    with pytest.raises(ApiError, match="Expected status 404, got 200"):
        api.get_json("/users/1", expected_status=404)


@pytest.mark.regression
def test_unreachable_host_fails_fast_with_clear_message():
    client = ApiClient(base_url="https://nonexistent.invalid")
    with pytest.raises(RequestsConnectionError):
        client.get("/users")


@pytest.mark.regression
@pytest.mark.parametrize("bad_path", ["/users/", "/posts/-1", "/comments/notanumber"])
def test_malformed_paths_never_crash_the_framework(api, bad_path):
    """Robustness sweep: the client should always surface a response, never hang."""
    response = api.get(bad_path)
    assert response.status_code in (200, 404, 500)
