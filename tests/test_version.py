"""The generated client embeds the package version, so a version bump must regenerate it."""

import re
from pathlib import Path

import client
from client.api_client import ApiClient

ROOT = Path(__file__).resolve().parent.parent


def package_version() -> str:
    match = re.search(r'^version = "(.+)"$', (ROOT / "pyproject.toml").read_text(), re.MULTILINE)
    assert match
    return match.group(1)


def test_client_version_matches_package():
    assert client.__version__ == package_version()


def test_user_agent_matches_package():
    assert ApiClient().user_agent == f"OpenAPI-Generator/{package_version()}/python"
