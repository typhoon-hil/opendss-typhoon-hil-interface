"""comp_simdss: helpers that need no OpenDSS engine, plus a few that use FakeMdl."""
import pytest

from dss_thcc_lib.component_scripts import comp_simdss


# ---------------------------------------------------------------- command builder
def test_build_dss_new_command_keeps_property_order_and_formats_values():
    cmd = comp_simdss.build_dss_new_command("LINE", "sw1", {"bus1": "a", "phases": 3, "r1": 1e-06})
    assert cmd == "new LINE.sw1 bus1=a phases=3 r1=1e-06"


def test_build_dss_new_command_with_no_properties():
    assert comp_simdss.build_dss_new_command("REACTOR", "x", {}) == "new REACTOR.x "


# ---------------------------------------------------------------- number formatting
@pytest.mark.parametrize("value, expected", [
    (0.5, "500.00 m"),
    (1, "1.00 "),
    (12.5, "12.50 "),
    (1500, "1.50 k"),
    (2.5e6, "2.50 M"),
    (3e9, "3.00 G"),
    (4e-3, "4.00 m"),
    (7e-6, "7.00 µ"),
    (1e-9, "1.00 p"),
    (5e12, "5.00e12"),
    (-1500, "-1.50 k"),
])
def test_sc_notation(value, expected):
    assert comp_simdss.sc_notation(value) == expected


def test_sc_notation_decimals():
    assert comp_simdss.sc_notation(1234.5678, num_decimals=1) == "1.2 k"


def test_format_report_line_overwrites_at_position():
    assert comp_simdss.format_report_line("a" * 10, "XYZ", 2) == "aaXYZaaaaa"


def test_format_report_line_sub_item_marker():
    assert comp_simdss.format_report_line("a" * 10, "XYZ", 2, sub_item=True) == " -XYZaaaaa"


# ------------------------------------------------------------ model-tree walker
def test_get_all_dss_elements_finds_top_level_components_of_a_type(mdl):
    top = mdl.create_component("OpenDSS/Storage", name="ST_TOP")
    mdl.create_component("OpenDSS/Load", name="LD_TOP")
    sub, _ = mdl.new_subsystem("Group")
    mdl.create_port(name="P", parent=sub)  # ports must be skipped, not crash the walk

    assert comp_simdss.get_all_dss_elements(mdl, comp_type=["Storage"]) == [top]


def test_get_all_dss_elements_finds_components_inside_subsystems(mdl):
    # Regression: the recursive call used to pass [mdl.get_mask(comp)] instead of
    # comp_type, so components inside subsystems were never found.
    sub, _ = mdl.new_subsystem("Group")
    nested = mdl.create_component("OpenDSS/Storage", parent=sub, name="ST_NESTED")

    assert comp_simdss.get_all_dss_elements(mdl, comp_type=["Storage"]) == [nested]


def test_get_all_dss_elements_skips_disabled_components(mdl):
    comp = mdl.create_component("OpenDSS/Storage", name="ST")
    comp.enabled = False

    assert comp_simdss.get_all_dss_elements(mdl, comp_type=["Storage"]) == []


def test_get_all_dss_elements_returns_empty_for_empty_model(mdl):
    assert comp_simdss.get_all_dss_elements(mdl, comp_type=["Storage", "Load"]) == []


# ------------------------------------------------------------ handler guard rails
def test_command_buttons_rejects_unknown_property_name(mdl):
    # Needs the real engine: command_buttons imports opendssdirect before it looks at the name.
    pytest.importorskip("opendssdirect")
    _, mask = mdl.new_subsystem("SimDSS")
    unknown_prop = mdl.prop(mask, "show_nothing")

    with pytest.raises(ValueError, match="Unrecognized property: 'show_nothing'"):
        comp_simdss.command_buttons(mdl, mask, unknown_prop)



# --------------------------------------------------------- OpenDSS object names
def test_dss_object_name_matches_tse_to_opendss_naming(mdl):
    # Regression: names were built as fqn.replace(".", "_"), but tse_to_opendss uses "-"
    # for elements inside subsystems and the plain name for buses, so nested elements
    # (e.g. LINE.ZONE-COUPLING1) were never found in the OpenDSS circuit.
    zone, _ = mdl.new_subsystem("Zone")
    top_line = mdl.create_component("OpenDSS/Line", name="Line1")
    top_bus = mdl.create_component("OpenDSS/Bus", name="Bus1")
    nested_coupling = mdl.create_component("OpenDSS/Coupling", parent=zone, name="Coupling1")
    nested_bus = mdl.create_component("OpenDSS/Bus", parent=zone, name="BusZ")

    assert comp_simdss.dss_object_name(mdl, top_line) == "LINE1"
    assert comp_simdss.dss_object_name(mdl, top_bus) == "BUS1"
    assert comp_simdss.dss_object_name(mdl, nested_coupling) == "ZONE-COUPLING1"
    assert comp_simdss.dss_object_name(mdl, nested_bus) == "BUSZ"


# ------------------------------------------------- sim_with_opendss error re-raise
class _CodeBasedError(Exception):
    """Mimics Typhoon exceptions: built from a numeric code, looked up in a table.
    Rebuilding it from a plain message string fails inside __init__ (KeyError)."""
    _MESSAGES = {205: "input is not connected"}

    def __init__(self, code):
        super().__init__(self._MESSAGES[code])


class _StubMdl:
    """Just enough of the mdl surface for sim_with_opendss to reach the export call."""

    def __init__(self, error):
        self._error = error

    def get_parent(self, handle):
        return "SimDSS"

    def get_model_file_path(self):
        raise self._error


@pytest.fixture
def converter_stub(monkeypatch):
    import sys
    import types
    pkg = types.ModuleType("tse_to_opendss")
    sub = types.ModuleType("tse_to_opendss.tse2tpt_base_converter")
    sub.tse2tpt = object()
    pkg.tse2tpt_base_converter = sub
    monkeypatch.setitem(sys.modules, "tse_to_opendss", pkg)
    monkeypatch.setitem(sys.modules, "tse_to_opendss.tse2tpt_base_converter", sub)


def test_sim_with_opendss_reraise_keeps_type_and_adds_location(converter_stub):
    pytest.importorskip("opendssdirect")
    with pytest.raises(ValueError) as info:
        comp_simdss.sim_with_opendss(_StubMdl(ValueError("boom")), "mask")
    assert str(info.value).startswith("boom (File: ")
    assert isinstance(info.value.__cause__, ValueError)


def test_sim_with_opendss_reraise_survives_exceptions_that_cannot_be_rebuilt(converter_stub):
    # Regression: `raise type(exc)(message)` crashed with KeyError for Typhoon's
    # code-based exceptions and hid the real error.
    pytest.importorskip("opendssdirect")
    original = _CodeBasedError(205)
    with pytest.raises(RuntimeError) as info:
        comp_simdss.sim_with_opendss(_StubMdl(original), "mask")
    message = str(info.value)
    assert message.startswith("_CodeBasedError: input is not connected (File: ")
    assert info.value.__cause__ is original


def test_comp_simdss_has_no_invalid_escape_sequences():
    import pathlib
    import warnings
    source = pathlib.Path(comp_simdss.__file__).read_text(encoding="utf-8")
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        compile(source, comp_simdss.__file__, "exec")
