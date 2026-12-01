"""In-memory stand-in for the Typhoon HIL schematic API object (``mdl``).

Every component script receives ``mdl`` as an argument, so the scripts can be
exercised without Typhoon: build a small model with ``FakeMdl``, call the script
function, then assert on the resulting items, connections and properties.

Design rules
------------
* Strict about the API surface: calling a method that is neither implemented nor
  listed in ``NOOP_DEFAULTS`` raises ``AttributeError``. This is deliberate: a
  script calling an ``mdl`` method that does not exist fails here too. If it is a
  real Typhoon method, add it below.
* Strict about reads: reading a property that was never seeded or set raises
  ``SchApiException``. Use ``seed()`` to give mask/component properties values.
  Writes create the property, because the fake does not know library schemas.
* Simplifications: no handler code runs (property-changed handlers, init code),
  no library lookups, no property validation. Tests drive the script functions
  directly. A mask is a separate item whose parent is its component, as in
  Typhoon, so ``mdl.get_parent(mask)`` returns the component.

Quick example::

    mdl = FakeMdl()
    comp, mask = mdl.new_subsystem("SW", ports=["A1", "A2"])
    mdl.seed(mask, switch_status=True)
    comp_manualsw.define_icon(mdl, mask)
    assert mdl.calls_to("set_component_icon_image")
"""
from __future__ import annotations

import functools
from dataclasses import dataclass


def _sch_api_exception():
    from typhoon.api.schematic_editor.exception import SchApiException
    return SchApiException


class Item:
    """Component, mask, port, junction, tag or connection (``kind`` says which)."""

    __slots__ = ("kind", "name", "parent", "type_name", "props", "disp", "children",
                 "mask", "start", "end", "enabled", "extra")

    def __init__(self, kind, name, parent, type_name=None, **extra):
        self.kind = kind
        self.name = name
        self.parent = parent
        self.type_name = type_name
        self.props = {}
        self.disp = {}
        self.children = []
        self.mask = None
        self.start = None
        self.end = None
        self.enabled = True
        self.extra = extra

    def path(self):
        names = []
        node = self
        while node is not None and node.kind != "root":
            names.append(node.name)
            node = node.parent
        return ".".join(reversed(names))

    def __repr__(self):
        return f"<{self.kind} {self.path() or '<root>'}>"


@dataclass(frozen=True)
class PropHandle:
    owner: Item
    name: str


@dataclass(frozen=True)
class TermHandle:
    owner: Item
    name: str


# Real API methods that the fake accepts and records but does not model.
# name -> value returned.
NOOP_DEFAULTS = {
    "set_port_properties": None,
    "set_tag_properties": None,
    "set_component_icon_image": None,
    "disp_component_icon_text": None,
    "refresh_icon": None,
    "set_color": None,
    "set_property_combo_values": None,
    "get_property_values": [],
    "get_property_type_attributes": {},
    "remove_property": None,
    "export_model_to_json": None,
    "unlink_component": None,
}


def _api(fn):
    @functools.wraps(fn)
    def wrapper(self, *args, **kwargs):
        self.calls.append((fn.__name__, args, kwargs))
        return fn(self, *args, **kwargs)
    return wrapper


class FakeMdl:
    def __init__(self, model_file_path="C:/fake/model.tse"):
        self.root = Item("root", "", None)
        self.calls = []        # (api_name, args, kwargs) for every API call
        self.messages = []     # (level, text) from info/warning/error
        self.prop_flags = {}   # PropHandle -> "enabled" | "disabled" | "hidden" | "visible"
        self.ns_vars = {}
        self.model_props = {}
        self.model_file_path = model_file_path

    # ------------------------------------------------------------ test helpers
    def seed(self, target, **values):
        """Define property values (and optional display values) on a component/mask."""
        for name, value in values.items():
            target.props[name] = value
        return target

    def seed_disp(self, target, **values):
        for name, value in values.items():
            target.disp[name] = value
        return target

    def new_subsystem(self, name, ports=(), parent=None, **kwargs):
        """Create an empty subsystem with the given ports. Returns (component, mask)."""
        comp = self.create_component("core/Empty Subsystem", parent=parent, name=name, **kwargs)
        for port in ports:
            self.create_port(name=port, parent=comp)
        return comp, self.get_mask(comp)

    def calls_to(self, api_name):
        return [(a, k) for n, a, k in self.calls if n == api_name]

    def messages_text(self, level=None):
        return [m for lvl, m in self.messages if level in (None, lvl)]

    @staticmethod
    def label(handle):
        if isinstance(handle, TermHandle):
            return f"{handle.owner.name}.{handle.name}"
        if isinstance(handle, Item):
            return handle.name
        return repr(handle)

    def connections(self, parent=None):
        """Connections in a scope as [(start_label, end_label)], for easy asserting."""
        scope = self._scope(parent)
        return [(self.label(c.start), self.label(c.end))
                for c in scope.children if c.kind == "connection"]

    def dump(self, parent=None, indent=0):
        """Readable tree of a scope, handy when a test fails."""
        scope = self._scope(parent)
        lines = []
        for child in scope.children:
            extra = ""
            if child.kind == "connection":
                extra = f" {self.label(child.start)} -> {self.label(child.end)}"
            lines.append("  " * indent + f"{child.kind}:{child.name}{extra}")
            if child.kind == "component" and child.children:
                lines.append(self.dump(child, indent + 1))
        return "\n".join(line for line in lines if line)

    # --------------------------------------------------------------- internals
    def _scope(self, parent):
        if parent is None:
            return self.root
        if isinstance(parent, Item) and parent.kind == "mask":
            return parent.parent
        return parent

    def _unique_name(self, scope, base):
        taken = {c.name for c in scope.children}
        n = 1
        while f"{base}{n}" in taken:
            n += 1
        return f"{base}{n}"

    def _add(self, kind, parent, name, type_name=None, **extra):
        scope = self._scope(parent)
        if name is None:
            base = (type_name or kind).split("/")[-1]
            name = self._unique_name(scope, base)
        elif kind != "connection" and any(c.name == name and c.kind != "connection" for c in scope.children):
            raise _sch_api_exception()(f"Item named {name!r} already exists in {scope!r}")
        item = Item(kind, name, scope, type_name, **extra)
        scope.children.append(item)
        return item

    @staticmethod
    def _owner_scope(handle):
        if isinstance(handle, TermHandle):
            return handle.owner.parent
        return handle.parent

    # ------------------------------------------------------- creation / lookup
    @_api
    def create_component(self, type_name, parent=None, name=None, **kwargs):
        return self._add("component", parent, name, type_name, **kwargs)

    @_api
    def create_port(self, *args, name=None, parent=None, **kwargs):
        if args:
            raise TypeError("FakeMdl.create_port: pass name=/parent= as keywords")
        return self._add("port", parent, name, **kwargs)

    @_api
    def create_junction(self, *args, name=None, parent=None, **kwargs):
        if args:
            raise TypeError("FakeMdl.create_junction: pass name=/parent= as keywords")
        return self._add("junction", parent, name, **kwargs)

    @_api
    def create_tag(self, *args, name=None, parent=None, value=None, **kwargs):
        if args:
            raise TypeError("FakeMdl.create_tag: pass name=/parent= as keywords")
        return self._add("tag", parent, name, value=value, **kwargs)

    @_api
    def create_mask(self, comp):
        return self.get_mask(comp)

    @_api
    def create_connection(self, start, end=None, name=None, **kwargs):
        scope_a = self._owner_scope(start)
        scope_b = self._owner_scope(end) if end is not None else scope_a
        if scope_a is not scope_b:
            raise _sch_api_exception()(
                f"Cannot connect {start!r} and {end!r}: they are in different scopes")
        conn = self._add("connection", scope_a, name)
        conn.start, conn.end = start, end
        return conn

    @_api
    def get_item(self, name, parent=None, item_type=None):
        for child in self._scope(parent).children:
            if child.name == name and (item_type is None or child.kind == item_type):
                return child
        return None

    @_api
    def get_items(self, parent=None, item_type=None):
        return [c for c in self._scope(parent).children
                if item_type is None or c.kind == item_type]

    @_api
    def get_mask(self, comp):
        if comp.kind == "mask":
            return comp
        if comp.mask is None:
            comp.mask = Item("mask", comp.name, comp)
        return comp.mask

    @_api
    def get_sub_level_handle(self, comp):
        return comp

    @_api
    def prop(self, handle, name):
        return PropHandle(handle, name)

    @_api
    def term(self, comp, name):
        return TermHandle(comp, name)

    # ------------------------------------------------------------ introspection
    @_api
    def get_name(self, handle):
        return handle.name

    @_api
    def get_parent(self, handle):
        if isinstance(handle, (PropHandle, TermHandle)):
            return handle.owner
        parent = handle.parent
        return None if parent is None or parent.kind == "root" else parent

    @_api
    def get_fqn(self, handle):
        return handle.path()

    @_api
    def get_component_type_name(self, handle):
        if not isinstance(handle, Item) or handle.kind != "component":
            raise _sch_api_exception()(f"{handle!r} is not a component")
        type_name = handle.type_name or ""
        if type_name.split("/")[-1] in ("Empty Subsystem", "Subsystem"):
            return ""
        return type_name.split("/")[-1]

    @_api
    def is_enabled(self, handle):
        return handle.enabled

    @_api
    def get_position(self, handle):
        return handle.extra.get("position", (0, 0))

    @_api
    def set_position(self, handle, position):
        handle.extra["position"] = position

    # -------------------------------------------------------------- connections
    @_api
    def find_connections(self, first, second=None):
        scope = self._owner_scope(first)
        found = []
        for conn in scope.children:
            if conn.kind != "connection":
                continue
            ends = (conn.start, conn.end)
            if first in ends and (second is None or second in ends):
                found.append(conn)
        return found

    @_api
    def get_connected_items(self, handle):
        # Real API (since t_sw bdfb3d2, Jan 2025): only components and masks are accepted;
        # ports, terminals and junctions raise. Use find_connections() for those.
        if not (isinstance(handle, Item) and handle.kind in ("component", "mask")):
            raise _sch_api_exception()(
                "API method get_connected_items parameter must be a component or mask item handle.")
        others = []
        for conn in self.find_connections(handle):
            others.append(conn.end if conn.start == handle else conn.start)
        return others

    @_api
    def delete_item(self, handle):
        if isinstance(handle, (PropHandle, TermHandle)):
            raise _sch_api_exception()("Only items can be deleted")
        scope = handle.parent
        if handle.kind != "connection":
            for conn in list(scope.children):
                if conn.kind != "connection":
                    continue
                for end in (conn.start, conn.end):
                    owner = end.owner if isinstance(end, TermHandle) else end
                    if owner is handle:
                        scope.children.remove(conn)
                        break
        if handle in scope.children:
            scope.children.remove(handle)

    # --------------------------------------------------------------- properties
    def _read(self, prop, store):
        owner = prop.owner
        if prop.name in store:
            return store[prop.name]
        if store is owner.disp and prop.name in owner.props:
            return owner.props[prop.name]
        raise _sch_api_exception()(
            f"Property {prop.name!r} of {owner!r} was never set; seed it with FakeMdl.seed()")

    @_api
    def get_property_value(self, prop):
        return self._read(prop, prop.owner.props)

    @_api
    def get_property_disp_value(self, prop):
        return self._read(prop, prop.owner.disp)

    @_api
    def set_property_value(self, prop, value):
        prop.owner.props[prop.name] = value

    @_api
    def set_property_disp_value(self, prop, value):
        prop.owner.disp[prop.name] = value

    @_api
    def enable_property(self, prop):
        self.prop_flags[prop] = "enabled"

    @_api
    def disable_property(self, prop):
        self.prop_flags[prop] = "disabled"

    @_api
    def hide_property(self, prop):
        self.prop_flags[prop] = "hidden"

    @_api
    def show_property(self, prop):
        self.prop_flags[prop] = "visible"

    # --------------------------------------------------- namespace vars / model
    @_api
    def get_ns_var(self, name):
        return self.ns_vars.get(name)

    @_api
    def set_ns_var(self, name, value):
        self.ns_vars[name] = value

    @_api
    def get_ns_vars(self):
        return dict(self.ns_vars)

    @_api
    def get_model_file_path(self):
        return self.model_file_path

    @_api
    def get_model_property_value(self, name):
        return self.model_props.get(name)

    @_api
    def set_model_property_value(self, name, value):
        self.model_props[name] = value

    # ---------------------------------------------------------------- messages
    @_api
    def info(self, message, *args, **kwargs):
        self.messages.append(("info", str(message)))

    @_api
    def warning(self, message, *args, **kwargs):
        self.messages.append(("warning", str(message)))

    @_api
    def error(self, message, *args, **kwargs):
        self.messages.append(("error", str(message)))

    # ------------------------------------------------------- unmodelled methods
    def __getattr__(self, name):
        # Only called when normal lookup fails.
        if name in NOOP_DEFAULTS:
            default = NOOP_DEFAULTS[name]

            def noop(*args, **kwargs):
                self.calls.append((name, args, kwargs))
                return default() if callable(default) else default
            return noop
        if name.startswith("__"):
            raise AttributeError(name)
        raise AttributeError(
            f"FakeMdl has no API method {name!r}. If it is a real Typhoon schematic API "
            f"method, implement it in tests_unit/fakes/fake_mdl.py (or add it to NOOP_DEFAULTS)."
        )
