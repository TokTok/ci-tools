#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright © 2026 The TokTok team
import os
import re
import sys


def detect_project_name(root_dir: str = ".") -> str | None:
    """Detect the CMake project() name from CMakeLists.txt."""
    cmake_path = os.path.join(root_dir, "CMakeLists.txt")
    if not os.path.exists(cmake_path):
        return None

    with open(cmake_path, "r", encoding="utf-8") as f:
        match = re.search(r"project\(\s*([^\s)]+)", f.read())
        if match:
            return match.group(1).strip("\"'")
    return None


def require_project_name(root_dir: str = ".") -> str:
    name = detect_project_name(root_dir)
    if not name:
        raise RuntimeError(
            f"Could not detect project name from {root_dir}/CMakeLists.txt"
        )
    return name


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if args and args[0]:
        print(args[0])
    else:
        print(require_project_name())
    return 0


if __name__ == "__main__":
    sys.exit(main())
