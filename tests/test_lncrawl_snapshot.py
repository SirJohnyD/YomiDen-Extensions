import unittest

from tools.aggregate import dedupe


class LncrawlSnapshotTests(unittest.TestCase):
    def test_rejected_primary_domain_is_not_published_with_live_alias(self):
        plugin = {
            "id": "fixture",
            "name": "Fixture",
            "contentType": "novel",
            "sites": ["rejected.example", "live.example"],
        }
        _, published, skipped, _, _ = dedupe(
            [], [], [plugin], {}, {"rejected.example": "retired"}
        )
        self.assertEqual(published, [])
        self.assertEqual(skipped[0]["id"], "fixture")
        self.assertIn("retired", skipped[0]["reason"])


if __name__ == "__main__":
    unittest.main()
