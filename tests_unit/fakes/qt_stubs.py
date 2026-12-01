"""Stand-ins for PyQt5 / PySide6 so GUI-carrying scripts can be imported headless.

Several scripts (comp_simdss, comp_monitoring, gui_scripts/*) define Qt dialog
classes at import time. The unit tests never open a dialog, they only need the
module to import. ``install_if_missing()`` registers permissive stub modules for
both bindings, unless one of the real bindings is installed.

Every attribute looked up on a stub module or stub class returns another stub
class, so `class Foo(QtWidgets.QDialog, Ui_Foo)` and `QtCore.Qt.AlignCenter`
both work at import time.
"""
import importlib.machinery
import importlib.util
import sys
import types


class _StubMeta(type):
    def __getattr__(cls, name):
        if name.startswith("__"):
            raise AttributeError(name)
        stub = _StubMeta(name, (_Stub,), {})
        setattr(cls, name, stub)
        return stub


class _Stub(metaclass=_StubMeta):
    def __init__(self, *args, **kwargs):
        pass

    def __call__(self, *args, **kwargs):
        return _Stub()

    def __getattr__(self, name):
        if name.startswith("__"):
            raise AttributeError(name)
        return _Stub()


class _StubModule(types.ModuleType):
    def __getattr__(self, name):
        if name.startswith("__"):
            raise AttributeError(name)
        stub = _StubMeta(name, (_Stub,), {})
        setattr(self, name, stub)
        return stub


def _make(binding):
    pkg = _StubModule(binding)
    pkg.__path__ = []
    pkg.__spec__ = importlib.machinery.ModuleSpec(binding, None, is_package=True)
    sys.modules[binding] = pkg
    for sub in ("QtCore", "QtGui", "QtWidgets"):
        full = f"{binding}.{sub}"
        mod = _StubModule(full)
        mod.__spec__ = importlib.machinery.ModuleSpec(full, None)
        sys.modules[full] = mod
        setattr(pkg, sub, mod)


def install_if_missing():
    """Return True if stubs were installed."""
    for binding in ("PySide6", "PyQt5"):
        if binding in sys.modules or importlib.util.find_spec(binding) is not None:
            return False
    _make("PySide6")
    _make("PyQt5")
    return True
