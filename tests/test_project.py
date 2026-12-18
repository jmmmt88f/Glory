from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from config_ob56 import CONFIG, ENDPOINTS
from clan_client import get_request_join_clan_request, get_quit_clan_request


class ProjectTests(unittest.TestCase):
    def test_config(self):
        self.assertEqual(CONFIG["release_version"], "OB56")
        self.assertEqual(CONFIG["client_version"], "1.135.3")
        self.assertEqual(
            set(ENDPOINTS),
            {"major_login", "get_login_data", "request_join_clan", "quit_clan"},
        )

    def test_payload_lengths(self):
        self.assertEqual(len(get_request_join_clan_request()["data"]), 16)
        self.assertEqual(len(get_quit_clan_request()["data"]), 16)

    def test_capture_files_exist(self):
        request_files = list((ROOT / "captures" / "requests").glob("*.txt"))
        decoded_files = list((ROOT / "captures" / "decoded").glob("*.txt"))
        self.assertEqual(len(request_files), 4)
        self.assertEqual(len(decoded_files), 4)

    def test_no_bearer_tokens_in_captures(self):
        for path in (ROOT / "captures" / "requests").glob("*.txt"):
            content = path.read_text(encoding="utf-8")
            self.assertNotRegex(
                content,
                r"(?im)^Authorization\\s*:\\s*Bearer\\s+(?!\\[REDACTED)[A-Za-z0-9_.-]{20,}",
            )


if __name__ == "__main__":
    unittest.main()
