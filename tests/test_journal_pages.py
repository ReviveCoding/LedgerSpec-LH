from pathlib import Path
import json
import unittest
from unittest.mock import patch

from ledgerspec_lh import public_batch
from ledgerspec_lh.core import Blocked
from ledgerspec_lh.general_journal import validate_general_journals
from ledgerspec_lh.planning import ToolCall


class JournalPageTests(unittest.TestCase):
    def test_validate_accounts_once_after_reading_a_page(self):
        sample = json.loads((Path(__file__).resolve().parents[1] / "examples/journal.json").read_text())
        entries = [dict(sample["journal_entries"][0], id=str(index)) for index in range(101)]
        lines = [dict(line, entry_id=entry["id"]) for entry in entries for line in sample["journal_lines"]]
        lines[-1]["account_id"] = "missing"
        batch = public_batch.PublicBatchMCP("GENERAL_JOURNALS", {
            "accounts": sample["accounts"], "journal_entries": entries, "journal_lines": lines,
        })
        def call(name, **args):
            return batch.call(ToolCall(name=name, arguments=args))
        with patch.object(public_batch, "account_ids", wraps=public_batch.account_ids) as prepare:
            with self.assertRaises(Blocked):
                call("validate_general_journal_page", page_index=0)
            self.assertEqual(prepare.call_count, 0)
            for i in range(2):
                call("read_public_page", page_index=i)
                call("validate_general_journal_page", page_index=i)
            self.assertEqual(prepare.call_count, 1)
        decisions = call("finalize_public_analysis")["decisions"]
        self.assertEqual(decisions, validate_general_journals(sample["accounts"], entries, lines))
        self.assertEqual(decisions[-1]["status"], "INVALID_SCHEMA")
