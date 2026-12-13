import json
import os
import unittest
from unittest import mock

from scripts.course import gemini_api


class _Response:
    def __init__(self, body):
        self._body = json.dumps(body).encode("utf-8")

    def read(self):
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


class GeminiModelSelectionTest(unittest.TestCase):
    """GitHub Actions passes "" for an undefined `vars.GEMINI_MODEL`; that must mean the default model."""

    def _requested_url(self, env):
        seen = {}

        def fake_urlopen(request, timeout=0):
            seen["url"] = request.full_url
            return _Response({"candidates": [{"content": {"parts": [{"text": "{}"}]}}],
                              "usageMetadata": {}, "modelVersion": "test"})

        with mock.patch.dict(os.environ, env, clear=False), \
                mock.patch.object(gemini_api, "_load_local_config"), \
                mock.patch.object(gemini_api, "urlopen", fake_urlopen):
            try:
                gemini_api.generate([{"role": "user", "content": "x"}])
            except (KeyError, TypeError, RuntimeError):
                pass  # response parsing details are outside this test
        return seen.get("url", "")

    def test_empty_model_variable_uses_default(self):
        url = self._requested_url({"GEMINI_API_KEY": "test-key", "GEMINI_MODEL": ""})
        self.assertIn(f"/models/{gemini_api.DEFAULT_MODEL}:generateContent", url)

    def test_explicit_model_variable_is_used(self):
        url = self._requested_url({"GEMINI_API_KEY": "test-key", "GEMINI_MODEL": "gemini-test-model"})
        self.assertIn("/models/gemini-test-model:generateContent", url)

    def test_unsafe_model_name_is_rejected(self):
        with mock.patch.dict(os.environ, {"GEMINI_API_KEY": "test-key", "GEMINI_MODEL": "../x"}), \
                mock.patch.object(gemini_api, "_load_local_config"):
            with self.assertRaises(ValueError):
                gemini_api.generate([{"role": "user", "content": "x"}])


if __name__ == "__main__":
    unittest.main()
