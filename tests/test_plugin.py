import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PackageTest(unittest.TestCase):
    def test_gemini_extension(self):
        extension = json.loads((ROOT / "gemini-extension.json").read_text())
        self.assertEqual(extension["name"], "infron")
        self.assertTrue(extension["version"])
        self.assertTrue((ROOT / "skills").is_dir())
        self.assertNotIn("mcpServers", extension)
        self.assertNotIn("settings", extension)
