#!/usr/bin/env bash
# List every file tracked by git in this repository, sorted by path.
set -euo pipefail

git ls-files -z | tr '\0' '\n' | sort
