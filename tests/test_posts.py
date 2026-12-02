"""Write-path tests for the /posts resource (JSONPlaceholder echoes writes)."""

import pytest


@pytest.mark.smoke
def test_create_post_echoes_payload(api, new_post_payload):
    response = api.post("/posts", json=new_post_payload)
    assert response.status_code == 201

    body = response.json()
    assert body["title"] == new_post_payload["title"]
    assert body["body"] == new_post_payload["body"]
    assert body["userId"] == new_post_payload["userId"]
    assert body["id"] == 101  # JSONPlaceholder assigns the next id after the 100 seeded posts


@pytest.mark.regression
def test_update_post_fully(api, new_post_payload):
    response = api.put("/posts/1", json=new_post_payload)
    assert response.status_code == 200

    body = response.json()
    assert body["id"] == 1
    assert body["title"] == new_post_payload["title"]


@pytest.mark.regression
def test_delete_post(api):
    response = api.delete("/posts/1")
    assert response.status_code == 200
    assert response.json() == {}


@pytest.mark.regression
@pytest.mark.parametrize("post_id", [1, 7, 42, 100])
def test_each_seeded_post_has_required_fields(api, post_id):
    post = api.get_json(f"/posts/{post_id}")
    assert post["id"] == post_id
    assert post["title"]
    assert post["body"]
    assert 1 <= post["userId"] <= 10
