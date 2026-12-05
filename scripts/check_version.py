"""Fail the release if the package version and pyproject version disagree."""

import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

pyproject_version = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]["version"]
init_source = (ROOT / "src" / "discount" / "__init__.py").read_text()
match = re.search(r'^__version__ = "([^"]+)"', init_source, re.MULTILINE)
if match is None:
    sys.exit("discount/__init__.py does not define __version__")

package_version = match.group(1)
if package_version != pyproject_version:
    sys.exit(
        f"version mismatch: pyproject.toml has {pyproject_version}, "
        f"discount.__version__ is {package_version}"
    )
print(f"version {package_version} OK")
