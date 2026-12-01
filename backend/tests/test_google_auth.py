"""Tests for Google Identity Services OAuth login and auth provider discovery."""
import pytest
from sqlalchemy import select

from app.api import identity
from app.core.config import get_settings
from app.domain.models import User


def test_auth_providers_reflects_google_configuration(client, monkeypatch):
    monkeypatch.setenv("GOOGLE_CLIENT_ID", "")
    get_settings.cache_clear()
    res = client.get("/api/v1/auth/providers")
    assert res.status_code == 200
    body = res.json()
    assert body["google_enabled"] is False
    assert body["google_client_id"] == ""

    monkeypatch.setenv("GOOGLE_CLIENT_ID", "test-client-123.apps.googleusercontent.com")
    get_settings.cache_clear()
    res2 = client.get("/api/v1/auth/providers")
    assert res2.status_code == 200
    body2 = res2.json()
    assert body2["google_enabled"] is True
    assert body2["google_client_id"] == "test-client-123.apps.googleusercontent.com"
    get_settings.cache_clear()


def test_google_login_disabled_returns_503(client, monkeypatch):
    monkeypatch.setenv("GOOGLE_CLIENT_ID", "")
    get_settings.cache_clear()
    res = client.post("/api/v1/auth/google", json={"credential": "x" * 40})
    assert res.status_code == 503


def test_google_login_creates_and_reuses_traveler(client, db, monkeypatch):
    monkeypatch.setenv("GOOGLE_CLIENT_ID", "test-client-123.apps.googleusercontent.com")
    get_settings.cache_clear()

    def fake_verify(credential: str, expected_client_id: str) -> dict:
        assert expected_client_id == "test-client-123.apps.googleusercontent.com"
        return {"email": "nomad.google@example.com", "name": "Aigerim Nomad"}

    monkeypatch.setattr(identity, "verify_google_id_token", fake_verify)

    first = client.post("/api/v1/auth/google", json={"credential": "valid-google-token-" + "a" * 20})
    assert first.status_code == 200
    data1 = first.json()
    assert data1["access_token"]
    assert data1["user"]["email"] == "nomad.google@example.com"
    assert data1["user"]["role"] == "traveler"

    second = client.post("/api/v1/auth/google", json={"credential": "valid-google-token-" + "b" * 20})
    assert second.status_code == 200
    assert second.json()["user"]["id"] == data1["user"]["id"]

    # Deactivated user cannot sign in via Google
    user = db.scalar(select(User).where(User.email == "nomad.google@example.com"))
    user.is_active = False
    db.commit()
    blocked = client.post("/api/v1/auth/google", json={"credential": "valid-google-token-" + "c" * 20})
    assert blocked.status_code == 401
    get_settings.cache_clear()


def test_verify_google_id_token_parses_tokeninfo(monkeypatch):
    import io
    import json

    class FakeResp(io.BytesIO):
        def __enter__(self):
            return self
        def __exit__(self, *args):
            return False

    def fake_urlopen(req, timeout=10):
        assert "oauth2.googleapis.com/tokeninfo" in req.full_url
        return FakeResp(json.dumps({
            "aud": "client-xyz.apps.googleusercontent.com",
            "email": "User@Gmail.com",
            "email_verified": "true",
            "name": "Nurasyl",
        }).encode("utf-8"))

    monkeypatch.setattr(identity, "urlopen", fake_urlopen)
    claims = identity.verify_google_id_token("fake-jwt-" + "x" * 25, "client-xyz.apps.googleusercontent.com")
    assert claims == {"email": "user@gmail.com", "name": "Nurasyl"}
