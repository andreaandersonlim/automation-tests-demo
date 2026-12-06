from assertpy import assert_that, soft_assertions

from api import endpoints
import pytest

@pytest.mark.parametrize(
    "user_id, post_id, title, body",
    [
        (1, 1, "sunt aut facere repellat provident occaecati excepturi optio reprehenderit", "quia et suscipit\nsuscipit recusandae consequuntur expedita et cum\nreprehenderit molestiae ut ut quas totam\nnostrum rerum est autem sunt rem eveniet architecto"),
        (1, 2, "qui est esse", "est rerum tempore vitae\nsequi sint nihil reprehenderit dolor beatae ea dolores neque\nfugiat blanditiis voluptate porro vel nihil molestiae ut reiciendis\nqui aperiam non debitis possimus qui neque nisi nulla"),
    ],
)
def test_get_posts(client, user_id: int, post_id: int, title: str, body: str):
    response = client.get(f"{endpoints.POSTS}/{post_id}")
    assert_that(response.status_code == 200)
    response_json = response.json()
    with soft_assertions():
        assert_that(response_json.get("userId")).is_equal_to(user_id)
        assert_that(response_json.get("id")).is_equal_to(post_id)
        assert_that(response_json.get("title")).is_equal_to(title)
        assert_that(response_json.get("body")).is_equal_to(body)