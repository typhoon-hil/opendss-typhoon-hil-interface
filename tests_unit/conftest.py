"""Unit-test harness that runs WITHOUT Typhoon HIL Control Center.

Run from the repository root:

    python -m pytest -c tests_unit/pytest.ini tests_unit

This suite is separate from ``tests/`` on purpose: ``tests/`` drives a real
Typhoon installation (its conftest imports ``typhoon.api.schematic_editor`` and
the root ``pytest.ini`` needs the allure plugin), so it cannot run on CI.

What this conftest sets up before any script is imported:
  * minimal ``typhoon.*`` stubs, if the real package is missing (fakes/typhoon_stubs.py)
  * minimal PyQt5/PySide6 stubs, if neither is installed (fakes/qt_stubs.py)
  * ``importlib.find_loader`` shim: removed in Python 3.12, but the scripts still call
    it to detect PySide6 (and on 3.11 it raises for the Qt stubs). Applied on all
    versions. Tests-only; the scripts themselves are not modified.
  * a headless matplotlib backend
"""
import importlib
import importlib.util
import os
import pathlib
import sys

import pytest

os.environ.setdefault("MPLBACKEND", "Agg")

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

# Installed on every Python version, not only 3.12+: on 3.11 the real
# find_loader raises ValueError for the Qt stub modules (their __loader__ is
# None), which broke collection. One shim keeps behavior identical everywhere.
def _find_loader(name, path=None):
    spec = importlib.util.find_spec(name)
    return getattr(spec, "loader", None)


importlib.find_loader = _find_loader

from tests_unit.fakes import qt_stubs, typhoon_stubs  # noqa: E402
from tests_unit.fakes.fake_mdl import FakeMdl  # noqa: E402

typhoon_stubs.install_if_missing()
qt_stubs.install_if_missing()


@pytest.fixture
def repo_root():
    return REPO_ROOT


@pytest.fixture
def mdl():
    """A fresh, empty FakeMdl."""
    return FakeMdl()
