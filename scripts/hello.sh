#!/usr/bin/env bash
# Print a friendly greeting for the given name (defaults to "world").
set -euo pipefail

name="${1:-world}"
echo "Hello, ${name}! The scripts folder works."
