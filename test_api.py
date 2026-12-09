import json
import tempfile
import unittest
from pathlib import Path
from app import app

class ApplicationAPITests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.data_file = Path(self.temp_dir.name) / "applications.json"
        self.data_file.write_text(json.dumps([{
            "application_id": "APPLICATION-0001",
            "role": "owner",
            "status": "pending",
            "submitted_date": "Submitted Date 1",
            "reviewer_role": "recruiter"
        }]), encoding="utf-8")
        import app as app_module
        self.original_file = app_module.DATA_FILE
        app_module.DATA_FILE = self.data_file
        self.client = app.test_client()

    def tearDown(self):
        import app as app_module
        app_module.DATA_FILE = self.original_file
        self.temp_dir.cleanup()

    def test_list_normal_case(self):
        response = self.client.get("/applications")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["count"], 1)

    def test_create_empty_input(self):
        response = self.client.post("/applications", json={})
        self.assertEqual(response.status_code, 400)
        self.assertIn("Missing required fields", response.get_json()["error"])

    def test_create_invalid_status(self):
        response = self.client.post("/applications", json={
            "application_id": "APPLICATION-TEST-2",
            "role": "owner",
            "status": "unknown",
            "submitted_date": "Synthetic date label",
            "reviewer_role": "viewer"
        })
        self.assertEqual(response.status_code, 400)
        self.assertIn("Invalid status", response.get_json()["error"])

    def test_status_endpoint(self):
        response = self.client.get("/applications/APPLICATION-0001/status")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "pending")

if __name__ == "__main__":
    unittest.main()
