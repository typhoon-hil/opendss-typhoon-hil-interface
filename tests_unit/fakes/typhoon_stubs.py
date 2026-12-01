"""Stand-ins for the Typhoon HIL modules that the scripts import at module level.

The component scripts are normally executed inside Typhoon HIL Control Center,
which provides the ``typhoon`` package. Outside of it (CI, a plain venv) those
imports fail, so ``install_if_missing()`` registers minimal replacements in
``sys.modules``. If the real ``typhoon`` package is importable, nothing is
replaced.

Only names that the scripts import are provided. The ITEM_* values are plain
strings; scripts also pass the literals "port"/"component" to ``get_item``, and
``FakeMdl`` uses the same strings for ``Item.kind``.
"""
import sys
import types


class SchApiException(Exception):
    """Mirrors typhoon.api.schematic_editor.exception.SchApiException."""


class SchematicAPI:
    """Placeholder so that `from typhoon.api.schematic_editor import SchematicAPI` works."""


def _module(name, is_package=False, **attrs):
    mod = types.ModuleType(name)
    if is_package:
        mod.__path__ = []  # lets `import typhoon.api.x` find submodules registered in sys.modules
    for key, value in attrs.items():
        setattr(mod, key, value)
    sys.modules[name] = mod
    return mod


def install_if_missing():
    """Register fake `typhoon.*` modules unless the real package is available."""
    try:
        import typhoon.api.schematic_editor  # noqa: F401
        return False
    except ImportError:
        pass

    typhoon = _module("typhoon", is_package=True)
    api = _module("typhoon.api", is_package=True)
    sch = _module("typhoon.api.schematic_editor", is_package=True, SchematicAPI=SchematicAPI)
    const = _module(
        "typhoon.api.schematic_editor.const",
        ITEM_COMPONENT="component",
        ITEM_CONNECTION="connection",
        ITEM_JUNCTION="junction",
        ITEM_PORT="port",
        ITEM_TAG="tag",
    )
    exception = _module("typhoon.api.schematic_editor.exception", SchApiException=SchApiException)
    hil = _module("typhoon.api.hil")

    typhoon.api = api
    api.schematic_editor = sch
    api.hil = hil
    sch.const = const
    sch.exception = exception
    return True
