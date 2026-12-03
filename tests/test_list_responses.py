"""Real records often lack optional fields, so these check that they parse."""

import pytest

from client import ApiClient, Configuration, DefaultApi
from tests.env import API_KEY, TENANT_ID, BASE_URL, HAS_CREDENTIALS

pytestmark = pytest.mark.skipif(
    not HAS_CREDENTIALS,
    reason="Requires real FASTCOMMENTS_API_KEY/TENANT_ID.",
)


@pytest.fixture
def api():
    config = Configuration(host=BASE_URL)
    config.api_key = {"api_key": API_KEY}
    return DefaultApi(ApiClient(configuration=config))


def test_sso_users(api):
    users = api.get_sso_users(TENANT_ID).users
    assert users
    assert all(user.id for user in users)


def test_badge_progress(api):
    progresses = api.get_user_badge_progress_list(TENANT_ID).user_badge_progresses
    assert progresses
    assert all(progress.id for progress in progresses)


def test_tenant_users_packages_and_notifications(api):
    assert all(user.id for user in api.get_tenant_users(TENANT_ID).tenant_users)
    assert all(package.id for package in api.get_tenant_packages(TENANT_ID).tenant_packages)
    assert all(notification.id for notification in api.get_notifications(TENANT_ID).notifications)
