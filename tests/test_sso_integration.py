"""Integration tests for FastComments SSO with real API calls."""

import time
import pytest

from client import ApiClient, ApiException, Configuration, PublicApi, DefaultApi
from client.api.public_api import (
    GetCommentsPublicOptions,
    CreateCommentPublicOptions,
)
from client.api.default_api import GetCommentsOptions

from sso import FastCommentsSSO, SecureSSOUserData, SimpleSSOUserData
from tests.env import API_KEY, TENANT_ID, BASE_URL, HAS_CREDENTIALS

# These tests hit the live API; skip unless real credentials are present in the environment.
pytestmark = pytest.mark.skipif(
    not HAS_CREDENTIALS,
    reason="Requires real FASTCOMMENTS_API_KEY/TENANT_ID.",
)


@pytest.fixture
def public_api():
    """Create PublicApi instance."""
    return PublicApi(ApiClient(configuration=Configuration(host=BASE_URL)))


@pytest.fixture
def default_api():
    """Create DefaultApi instance with API key authentication."""
    config = Configuration(host=BASE_URL)
    config.api_key = {"api_key": API_KEY}
    return DefaultApi(ApiClient(configuration=config))


@pytest.fixture
def mock_secure_user():
    """Create a mock secure SSO user with unique identifiers."""
    timestamp = int(time.time() * 1000)  # milliseconds
    return SecureSSOUserData(
        id=f"test-user-{timestamp}",
        email=f"test-{timestamp}@example.com",
        username=f"testuser{timestamp}",
        avatar="https://example.com/avatar.jpg"
    )


@pytest.fixture
def mock_simple_user():
    """Create a mock simple SSO user with unique identifiers."""
    timestamp = int(time.time() * 1000)  # milliseconds
    return SimpleSSOUserData(
        username=f"simple-user-{timestamp}",
        email=f"simple-{timestamp}@example.com",
        avatar="https://example.com/simple-avatar.jpg"
    )


def assert_authenticated_as(response, username):
    """A token the server does not recognize yields an anonymous user with no username."""
    assert response.user is not None
    assert response.user.username == username


def create_comment(public_api, url_id, username, text, sso_token):
    timestamp = int(time.time() * 1000)
    return public_api.create_comment_public(
        TENANT_ID,
        url_id,
        f"test-{timestamp}",
        {
            "comment": text,
            "date": timestamp,
            "commenterName": username,
            "url": "https://example.com/test-page",
            "urlId": url_id,
        },
        CreateCommentPublicOptions(sso=sso_token),
    )


class TestSecureSSOAPIIntegration:
    """Integration tests for Secure SSO with the FastComments API."""

    def test_get_comments_with_secure_sso(self, public_api, mock_secure_user):
        """Test getting comments using secure SSO."""
        sso_token = FastCommentsSSO.new_secure(API_KEY, mock_secure_user).create_token()

        response = public_api.get_comments_public(
            TENANT_ID, "sdk-test-page-secure", GetCommentsPublicOptions(sso=sso_token)
        )

        assert response.comments is not None
        assert_authenticated_as(response, mock_secure_user.username)

    def test_get_comments_with_default_api(self, default_api):
        """Test getting comments using DefaultApi with authentication."""
        response = default_api.get_comments(
            TENANT_ID, GetCommentsOptions(url_id="sdk-test-page-secure-admin")
        )

        assert response.comments is not None

    def test_create_comment_with_secure_sso(self, public_api, mock_secure_user):
        """Test creating a comment using secure SSO."""
        text = "Test comment with secure SSO from Python SDK"
        sso_token = FastCommentsSSO.new_secure(API_KEY, mock_secure_user).create_token()

        response = create_comment(
            public_api, "sdk-test-page-secure-comment", mock_secure_user.username, text, sso_token
        )

        assert text in response.comment.comment_html
        assert_authenticated_as(response, mock_secure_user.username)


class TestSimpleSSOAPIIntegration:
    """Integration tests for Simple SSO with the FastComments API."""

    def test_get_comments_with_simple_sso(self, public_api, mock_simple_user):
        """Test getting comments using simple SSO."""
        sso_token = FastCommentsSSO.new_simple(mock_simple_user).create_token()

        response = public_api.get_comments_public(
            TENANT_ID, "sdk-test-page-simple", GetCommentsPublicOptions(sso=sso_token)
        )

        assert response.comments is not None
        assert_authenticated_as(response, mock_simple_user.username)

    def test_create_comment_with_simple_sso(self, public_api, mock_simple_user):
        """Test creating a comment using simple SSO."""
        text = "Test comment with simple SSO from Python SDK"
        sso_token = FastCommentsSSO.new_simple(mock_simple_user).create_token()

        response = create_comment(
            public_api, "sdk-test-page-simple-comment", mock_simple_user.username, text, sso_token
        )

        assert text in response.comment.comment_html
        assert_authenticated_as(response, mock_simple_user.username)


class TestErrorHandling:
    """Test error handling with the API."""

    def test_invalid_tenant_id(self, public_api, mock_secure_user):
        """Test that invalid tenant ID raises an appropriate error."""
        sso_token = FastCommentsSSO.new_secure(API_KEY, mock_secure_user).create_token()

        with pytest.raises(ApiException) as exc_info:
            public_api.get_comments_public(
                "invalid-tenant-id", "test-page", GetCommentsPublicOptions(sso=sso_token)
            )

        assert exc_info.value.status >= 400

    def test_malformed_sso_data(self, public_api):
        """Test that malformed SSO data raises an appropriate error."""
        with pytest.raises(ApiException) as exc_info:
            public_api.get_comments_public(
                TENANT_ID, "test-page", GetCommentsPublicOptions(sso="invalid-sso-data")
            )

        assert exc_info.value.status >= 400

    def test_token_signed_with_wrong_key_is_rejected(self, public_api, mock_secure_user):
        """Test that a token the server cannot verify is an error, not an anonymous request."""
        sso_token = FastCommentsSSO.new_secure("not-the-api-key", mock_secure_user).create_token()

        with pytest.raises(ApiException) as exc_info:
            public_api.get_comments_public(
                TENANT_ID, "sdk-test-page-secure", GetCommentsPublicOptions(sso=sso_token)
            )

        assert exc_info.value.status == 401
