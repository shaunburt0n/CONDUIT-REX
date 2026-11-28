import json
import tempfile
import unittest
from pathlib import Path
from fastapi.testclient import TestClient
from backend.app import create_app


class ShellTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.client = TestClient(create_app(self.root), base_url="http://localhost:8765")
        self.addCleanup(self.client.close)

    def test_shell_and_status(self):
        self.assertIn("CONDUIT", self.client.get("/").text)
        self.assertEqual(self.client.get("/app.js").status_code, 200)
        self.assertFalse(self.client.get("/api/status").json()["provider_configured"])
        self.assertFalse((self.root / "rex").exists())

    def test_local_execution_is_logged(self):
        response = self.client.post("/api/shell/check", json={})
        self.assertEqual(response.status_code, 200)
        result = response.json()
        event = json.loads((self.root / "rex" / "events.jsonl").read_text())
        self.assertEqual(result["message"]["origin"], "local")
        self.assertEqual(event["execution_id"], result["message"]["execution_id"])
        self.assertEqual(event["provider_calls"], 0)
        self.assertEqual(event["inference_cost_usd"], 0)

    def test_cross_origin_rejected(self):
        self.assertEqual(self.client.post("/api/shell/check", json={}, headers={"Origin": "https://example.com"}).status_code, 403)
        self.assertEqual(self.client.get("/api/status", headers={"Host": "example.com"}).status_code, 400)
        self.assertFalse((self.root / "rex").exists())

    def test_log_failure_reported(self):
        (self.root / "rex").write_text("not a directory")
        self.assertEqual(self.client.post("/api/shell/check", json={}).status_code, 503)


if __name__ == "__main__":
    unittest.main()
