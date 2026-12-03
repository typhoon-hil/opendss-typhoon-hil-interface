"""Example of testing a component script against FakeMdl (comp_manualsw: open/short-circuit swap)."""
import pytest

from dss_thcc_lib.component_scripts import comp_manualsw

PORTS = [f"{ph}{n}" for ph in "ABC" for n in (1, 2)]


def build_switch(mdl, inner_prefix):
    """Subsystem with ports A1..C2 and one `<inner_prefix>_<phase>` component per phase."""
    comp, mask = mdl.new_subsystem("SW", ports=PORTS)
    for i, phase in enumerate("ABC"):
        mdl.create_component("core/placeholder", parent=comp, name=f"{inner_prefix}_{phase}",
                             position=(100 * i, 200))
    return comp, mask


def test_closing_replaces_open_circuits_with_short_circuits(mdl):
    comp, mask = build_switch(mdl, "OC")

    comp_manualsw.update_inner_structure(mdl, mask, True)

    for i, phase in enumerate("ABC"):
        assert mdl.get_item(f"OC_{phase}", parent=comp) is None
        short = mdl.get_item(f"SC_{phase}", parent=comp)
        assert short is not None and short.type_name == "Short Circuit"
        assert mdl.get_position(short) == (100 * i, 200)  # placed where the old one was
        assert mdl.get_property_value(mdl.prop(short, "circuit_connector")) == "true"
    assert sorted(mdl.connections(comp)) == sorted(
        [(f"{ph}1", f"SC_{ph}.p_node") for ph in "ABC"]
        + [(f"SC_{ph}.n_node", f"{ph}2") for ph in "ABC"]
    )


def test_opening_replaces_short_circuits_with_open_circuits(mdl):
    comp, mask = build_switch(mdl, "SC")

    comp_manualsw.update_inner_structure(mdl, mask, False)

    for phase in "ABC":
        assert mdl.get_item(f"SC_{phase}", parent=comp) is None
        assert mdl.get_item(f"OC_{phase}", parent=comp).type_name == "Open Circuit"


def test_update_is_idempotent(mdl):
    comp, mask = build_switch(mdl, "OC")
    comp_manualsw.update_inner_structure(mdl, mask, True)
    created_before = len(mdl.calls_to("create_component"))
    connections_before = mdl.connections(comp)

    comp_manualsw.update_inner_structure(mdl, mask, True)

    assert len(mdl.calls_to("create_component")) == created_before
    assert mdl.connections(comp) == connections_before


def test_existing_target_is_kept_when_both_exist(mdl):
    comp, mask = build_switch(mdl, "SC")
    for phase in "ABC":
        mdl.create_component("core/placeholder", parent=comp, name=f"OC_{phase}")

    comp_manualsw.update_inner_structure(mdl, mask, True)

    # OC_* removed, SC_* untouched (nothing new created, so no connections added)
    assert all(mdl.get_item(f"OC_{p}", parent=comp) is None for p in "ABC")
    assert all(mdl.get_item(f"SC_{p}", parent=comp) is not None for p in "ABC")
    assert mdl.connections(comp) == []


def test_creates_missing_circuits_when_nothing_to_replace(mdl):
    """Regression: with neither OC_* nor SC_* present, `position` was never assigned
    and the helper raised UnboundLocalError. Now the new component gets the default
    position (None) and is wired between the phase's ports."""
    comp, mask = mdl.new_subsystem("SW", ports=PORTS)

    comp_manualsw.update_inner_structure(mdl, mask, True)

    for phase in "ABC":
        short = mdl.get_item(f"SC_{phase}", parent=comp)
        assert short is not None and short.type_name == "Short Circuit"
    assert all(kwargs.get("position") is None for _, kwargs in mdl.calls_to("create_component"))
    assert sorted(mdl.connections(comp)) == sorted(
        [(f"{ph}1", f"SC_{ph}.p_node") for ph in "ABC"]
        + [(f"SC_{ph}.n_node", f"{ph}2") for ph in "ABC"]
    )


@pytest.mark.parametrize("closed, icon", [(True, "switch_closed_3ph.svg"), (False, "switch_open_3ph.svg")])
def test_define_icon(mdl, closed, icon):
    _, mask = mdl.new_subsystem("SW")
    mdl.seed(mask, switch_status=closed)

    comp_manualsw.define_icon(mdl, mask)

    (args, _), = mdl.calls_to("set_component_icon_image")
    assert args == (mask, f"images/{icon}")
