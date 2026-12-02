"""Shared configuration helpers — single source of truth for environment values."""

import os

# JSONPlaceholder is a free, hosted fake REST API designed for testing and prototyping.
BASE_URL = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")

REQUEST_TIMEOUT_SECONDS = 10
