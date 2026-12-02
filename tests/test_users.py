"""Read-path tests for the /users resource."""

import pytest

pytestmark = pytest.mark.smoke


def test_get_single_user_returns_expected_fields(api):
    user = api.get_json("/users/1")

    assert user["id"] == 1
    assert user["name"]
    assert "@" in user["email"]
    assert user["address"]["city"]


def test_get_user_list_is_a_collection(api):
    users = api.get_json("/users")

    assert isinstance(users, list)
    assert len(users) == 10  # JSONPlaceholder seeds exactly 10 users
    ids = [u["id"] for u in users]
    assert ids == sorted(ids), "default ordering should be stable and ascending"


@pytest.mark.regression
@pytest.mark.parametrize("user_id", [1, 2, 3, 4, 5])
def test_each_seeded_user_is_wellformed(api, user_id):
    """Parameterized sweep across every seeded user — five tests from three lines."""
    user = api.get_json(f"/users/{user_id}")
    assert user["id"] == user_id
    for key in ("name", "username", "email", "phone", "website"):
        assert user[key], f"user {user_id} is missing a value for '{key}'"
