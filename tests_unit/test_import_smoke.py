"""Every component/container script must at least import (with Typhoon and Qt stubbed).

Catches syntax errors, bad module-level imports and module-level NameErrors that
would otherwise only show up when Typhoon loads the script.
"""
import importlib
import pathlib

import pytest

PKG = "dss_thcc_lib.component_scripts"
BASE = pathlib.Path(__file__).resolve().parent.parent / "dss_thcc_lib" / "component_scripts"


def module_names():
    names = [f"{PKG}.{p.stem}" for p in sorted(BASE.glob("comp_*.py"))]
    names += [f"{PKG}.container.{p.stem}" for p in sorted((BASE / "container").glob("*_container.py"))]
    return names


@pytest.mark.parametrize("module_name", module_names())
def test_script_imports(module_name):
    importlib.import_module(module_name)
