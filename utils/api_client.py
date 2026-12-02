"""A thin, test-friendly HTTP client wrapping `requests`.

Why a wrapper instead of calling requests directly in tests:
- one place for timeouts, headers, base-URL joining and error formatting
- tests read as intent (`api.get("/users/1")`) instead of plumbing
- swapping the transport later (httpx, async) touches one file only
"""

from __future__ import annotations

import requests
from requests import Response, Session

from config import BASE_URL, REQUEST_TIMEOUT_SECONDS

DEFAULT_HEADERS = {"Accept": "application/json"}


class ApiError(AssertionError):
    """Raised when a response does not meet the test's explicit expectations."""

    def __init__(self, message: str, response: Response | None = None) -> None:
        super().__init__(message)
        self.response = response


class ApiClient:
    """Minimal REST client for test suites."""

    def __init__(self, base_url: str = BASE_URL, session: Session | None = None) -> None:
        self.base_url = base_url.rstrip("/")
        self.session = session or requests.Session()
        self.session.headers.update(DEFAULT_HEADERS)

    def _url(self, path: str) -> str:
        return f"{self.base_url}/{path.lstrip('/')}"

    def get(self, path: str, **kwargs) -> Response:
        return self.session.get(self._url(path), timeout=REQUEST_TIMEOUT_SECONDS, **kwargs)

    def post(self, path: str, json: dict | None = None, **kwargs) -> Response:
        return self.session.post(self._url(path), json=json, timeout=REQUEST_TIMEOUT_SECONDS, **kwargs)

    def put(self, path: str, json: dict | None = None, **kwargs) -> Response:
        return self.session.put(self._url(path), json=json, timeout=REQUEST_TIMEOUT_SECONDS, **kwargs)

    def delete(self, path: str, **kwargs) -> Response:
        return self.session.delete(self._url(path), timeout=REQUEST_TIMEOUT_SECONDS, **kwargs)

    def get_json(self, path: str, expected_status: int = 200, **kwargs):
        """GET and fail with a readable message unless the status matches."""
        response = self.get(path, **kwargs)
        self._assert_status(response, expected_status)
        return response.json()

    @staticmethod
    def _assert_status(response: Response, expected: int) -> None:
        if response.status_code != expected:
            body = response.text[:300]
            raise ApiError(
                f"Expected status {expected}, got {response.status_code} "
                f"for {response.request.method} {response.url}\nBody: {body}",
                response=response,
            )
