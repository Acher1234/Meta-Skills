#!/usr/bin/env python3
"""Offline tests for the Penpot Direct CLI helpers."""

from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import cli  # noqa: E402


class ByteDataTests(unittest.TestCase):
    def test_decodes_uint8array_json_object_in_numeric_order(self):
        self.assertEqual(cli.decode_byte_data({"10": 65, "2": 66, "0": 67}), b"CB" + b"A")

    def test_decodes_byte_list(self):
        self.assertEqual(cli.decode_byte_data([80, 81, 82]), b"PQR")

    def test_decodes_base64_string(self):
        self.assertEqual(cli.decode_byte_data("UEQ="), b"PD")

    def test_keeps_non_base64_text(self):
        self.assertEqual(cli.decode_byte_data("<svg />"), b"<svg />")


class ApiDocsTests(unittest.TestCase):
    def test_type_lookup_is_case_insensitive(self):
        name, data = cli.find_api_type({"Board": {"overview": "A board"}}, "board")
        self.assertEqual(name, "Board")
        self.assertEqual(data["overview"], "A board")

    def test_missing_type_has_actionable_error(self):
        with self.assertRaisesRegex(cli.BridgeError, "api-types"):
            cli.find_api_type({}, "Missing")


class OutputTests(unittest.TestCase):
    def test_requires_absolute_path(self):
        with self.assertRaisesRegex(cli.BridgeError, "absolute"):
            cli.absolute_output("relative.png", False)

    def test_refuses_overwrite_by_default(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "image.png"
            target.write_bytes(b"existing")
            with self.assertRaisesRegex(cli.BridgeError, "--force"):
                cli.absolute_output(str(target), False)
            self.assertEqual(target.read_bytes(), b"existing")

    def test_force_allows_existing_output_without_writing_during_validation(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "image.png"
            target.write_bytes(b"existing")
            self.assertEqual(cli.absolute_output(str(target), True), target)
            self.assertEqual(target.read_bytes(), b"existing")


class ParserTests(unittest.TestCase):
    def test_no_mcp_command_or_option_is_exposed(self):
        help_text = cli.build_parser().format_help()
        self.assertIn("no MCP server", help_text)
        self.assertNotIn("mcp_servers", help_text)

    def test_export_defaults_are_safe(self):
        args = cli.build_parser().parse_args(["export", "selection", "--output", "/tmp/out.png"])
        self.assertEqual(args.mode, "shape")
        self.assertEqual(args.format, "png")
        self.assertFalse(args.force)


if __name__ == "__main__":
    unittest.main()
