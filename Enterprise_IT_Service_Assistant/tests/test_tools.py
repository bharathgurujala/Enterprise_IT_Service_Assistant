import unittest

from app.tools import (
    get_asset,
    get_ticket,
    list_support_teams,
    prepare_incident_draft
)


class ToolTests(unittest.TestCase):

    def test_asset_lookup(self):
        self.assertTrue(
            get_asset("AST-1002")["ok"]
        )

    def test_unknown_asset(self):
        self.assertFalse(
            get_asset("AST-9999")["ok"]
        )

    def test_ticket_lookup(self):
        self.assertTrue(
            get_ticket("INC-2041")["ok"]
        )

    def test_support_teams(self):
        self.assertTrue(
            list_support_teams()["ok"]
        )

    def test_incident_draft(self):
        result = prepare_incident_draft(
            "AST-1002",
            "Screen flicker issue",
            "High"
        )

        self.assertTrue(result["ok"])

    def test_invalid_incident(self):
        result = prepare_incident_draft(
            "AST-9999",
            "",
            "High"
        )

        self.assertFalse(result["ok"])


if __name__ == "__main__":
    unittest.main()