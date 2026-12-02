# 🐍 PyTest API Lab

A production-grade **REST API test automation framework** built with Python, `pytest`, `requests`, and `jsonschema` — custom HTTP client, JSON-schema contract tests, negative-path coverage, and CI. Pairs with [sauce-automation-lab](https://github.com/trendzowner-cyber/sauce-automation-lab) to show both major QA toolchains: TypeScript/Playwright **and** Python/pytest.

[![API Tests](https://github.com/trendzowner-cyber/pytest-api-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/trendzowner-cyber/pytest-api-lab/actions/workflows/ci.yml)
[![pytest](https://img.shields.io/badge/pytest-0A9EDC?logo=pytest&logoColor=white)](https://pytest.org)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org)
[![MIT License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

## What it covers

| Suite | Resource | Scope |
|---|---|---|
| `tests/test_users.py` | `/users` | Field assertions, collection checks, parameterized well-formedness sweep |
| `tests/test_posts.py` | `/posts` | Create/Update/Delete echo behavior, seeded-data sweep |
| `tests/test_contract.py` | both | **JSON-schema contract tests** — shape changes fail loudly |
| `tests/test_negative.py` | edge cases | Soft-404 handling, client error messages, unreachable host, malformed paths |

Target API: [JSONPlaceholder](https://jsonplaceholder.typicode.com) — a hosted fake REST API designed for testing.

## Architecture

```
tests/*.py        ← thin, declarative specs (fixtures in, assertions out)
      │ fixtures from conftest.py
      ▼
utils/api_client.py ← one HTTP wrapper: timeouts, base URL, readable errors
      │
schemas/contracts.py ← JSON-schema contracts, validated via jsonschema
      │
config.py          ← single source for environment values
```

### Design decisions

- **Custom `ApiClient` wrapper** — tests read as intent (`api.get_json("/users/1")`); timeouts, headers, and error formatting live in one place. Swapping `requests` for `httpx` later touches one file.
- **Session-scoped fixture** — one connection pool per run, properly closed.
- **JSON-schema contract tests** — a backend field rename fails the suite immediately, with a precise validation error instead of a vague `KeyError`.
- **Negative-path suite** — soft-404 APIs, unreachable hosts, and malformed paths are tested explicitly, because real APIs misbehave in documented ways.
- **Markers** — `@pytest.mark.smoke` / `@pytest.mark.regression` / `@pytest.mark.schema` for selective runs (`pytest -m smoke`).
- **Parameterized sweeps** — five user IDs × one test function = five independently reported tests, from three lines of code.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest                          # full suite
pytest -m smoke                 # critical path only
pytest --html=report.html       # with HTML report
```

Override the target API with `API_BASE_URL=https://your-api.example.com pytest`.

## CI

GitHub Actions runs the suite on every push and pull request to `main`, plus a nightly smoke run. See [`.github/workflows/ci.yml`](.github/workflows/ci.yml).

## License

MIT — use it, fork it, learn from it.
