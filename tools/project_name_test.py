#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright © 2026 The TokTok team
import io
import pathlib
import tempfile
import unittest
from contextlib import redirect_stdout

from project_name import detect_project_name, main, require_project_name


class TestProjectName(unittest.TestCase):
    def test_multiline_project_declaration(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            (pathlib.Path(tmpdir) / "CMakeLists.txt").write_text(
                "cmake_minimum_required(VERSION 3.10)\nproject(\n  CiTools\n  VERSION 0.8.4\n  LANGUAGES CXX)\n",
                encoding="utf-8",
            )
            self.assertEqual(detect_project_name(tmpdir), "CiTools")
            self.assertEqual(require_project_name(tmpdir), "CiTools")

    def test_single_line_quoted_project_declaration(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            (pathlib.Path(tmpdir) / "CMakeLists.txt").write_text(
                'project("qTox")\n',
                encoding="utf-8",
            )
            self.assertEqual(detect_project_name(tmpdir), "qTox")

    def test_missing_cmake_returns_none(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            self.assertIsNone(detect_project_name(tmpdir))
            with self.assertRaises(RuntimeError):
                require_project_name(tmpdir)

    def test_cli_explicit_override(self) -> None:
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.assertEqual(main(["CustomName"]), 0)
        self.assertEqual(buf.getvalue().strip(), "CustomName")


if __name__ == "__main__":
    unittest.main()
