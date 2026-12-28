#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright © 2026 The TokTok team
import argparse
import sys
from dataclasses import dataclass

import verify_appimage
import verify_common
from lib import git, github


@dataclass
class Config:
    tag: str
    repo: str


def parse_args() -> Config:
    parser = argparse.ArgumentParser(
        description="Run all reproducibility verifications."
    )
    parser.add_argument("--tag", help="Tag to verify", default=git.current_tag())
    parser.add_argument(
        "--repo", help="Repository name", default=verify_common.get_default_repo()
    )
    return Config(**vars(parser.parse_args()))


def main(config: Config) -> int:
    tag = config.tag
    repo = config.repo

    failed = []

    appimages = [verify_appimage.Config(tag=tag, repo=repo)]
    # Not every project has a Fil-C AppImage.
    if any(a.name.endswith("-filc.AppImage") for a in github.release_assets(tag)):
        appimages.append(
            verify_appimage.Config(
                tag=tag,
                repo=repo,
                docker_service="filc-appimage",
                artifact_suffix="-filc",
            )
        )

    for appimage in appimages:
        service = appimage.docker_service
        print(
            f"--- Running verify_appimage for {repo} {tag} ({service}) ---",
            file=sys.stderr,
        )
        if verify_appimage.main(appimage) != 0:
            failed.append(f"verify_appimage.py ({service})")

    if failed:
        print(f"Verifications failed: {', '.join(failed)}", file=sys.stderr)
        return 1

    print(f"All verifications passed for {repo} {tag}!", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(parse_args()))
