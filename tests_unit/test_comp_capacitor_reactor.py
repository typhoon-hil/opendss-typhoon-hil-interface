"""comp_capacitor / comp_reactor: inner wiring of the "In series" connection (FakeMdl)."""
import pytest

from dss_thcc_lib.component_scripts import comp_capacitor, comp_reactor

SERIES_PORTS = [f"{ph}{n}" for ph in "ABC" for n in (1, 2)]


@pytest.mark.parametrize("script, prefix", [(comp_capacitor, "C"), (comp_reactor, "L")])
@pytest.mark.parametrize("phases", ["1", "2", "3"])
def test_series_connection_wires_each_element_to_its_second_port(mdl, script, prefix, phases):
    # Regression: redo_connections called get_connected_items() on the A2/B2/C2 ports.
    # The real API only accepts components and masks there, so the handler raised and
    # the elements' n_node was never wired to the second-side ports.
    n = int(phases)
    comp, mask = mdl.new_subsystem("X", ports=[p for p in SERIES_PORTS if p[0] in "ABC"[:n]])
    # The library's inner structure always starts with the phase-A element.
    mdl.create_component("core/placeholder", parent=comp, name=f"{prefix}a")
    mdl.set_property_value(mdl.prop(comp, "tp_connection"), "In series")
    mdl.set_property_value(mdl.prop(comp, "phases"), phases)

    script.redo_connections(mdl, mask)

    for phase in "ABC"[:n]:
        element = mdl.get_item(f"{prefix}{phase.lower()}", parent=comp)
        assert element is not None
        port_2 = mdl.get_item(f"{phase}2", parent=comp, item_type="port")
        assert mdl.find_connections(port_2, mdl.term(element, "n_node")), f"{phase}2 not wired"


@pytest.mark.parametrize("script, prefix", [(comp_capacitor, "C"), (comp_reactor, "L")])
def test_series_wiring_is_idempotent(mdl, script, prefix):
    comp, mask = mdl.new_subsystem("X", ports=SERIES_PORTS)
    mdl.create_component("core/placeholder", parent=comp, name=f"{prefix}a")
    mdl.set_property_value(mdl.prop(comp, "tp_connection"), "In series")
    mdl.set_property_value(mdl.prop(comp, "phases"), "3")

    script.redo_connections(mdl, mask)
    first = sorted(mdl.connections(comp))
    script.redo_connections(mdl, mask)

    assert sorted(mdl.connections(comp)) == first
