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


@pytest.mark.xfail(strict=True, reason=(
    "Suspected pre-existing bug (present in git HEAD): the recursive call passes "
    "[mdl.get_mask(comp)] instead of comp_type, so components inside subsystems never match. "
    "tests/utils.py has a copy of this function that passes comp_type. Remove the xfail "
    "marker once comp_simdss.get_all_dss_elements is fixed."))
def test_get_all_dss_elements_finds_components_inside_subsystems(mdl):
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
