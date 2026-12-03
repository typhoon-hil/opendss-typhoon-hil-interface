"""Self-tests for FakeMdl, so a failing script test can be trusted to point at the script."""
import pytest
from typhoon.api.schematic_editor.exception import SchApiException

from tests_unit.fakes.fake_mdl import FakeMdl


def test_unknown_api_method_raises_with_hint(mdl):
    with pytest.raises(AttributeError, match="no API method 'definitely_not_an_api'"):
        mdl.definitely_not_an_api()


def test_noop_methods_are_recorded_not_modelled(mdl):
    comp, mask = mdl.new_subsystem("S")
    mdl.set_component_icon_image(mask, "images/x.svg")
    assert mdl.calls_to("set_component_icon_image") == [((mask, "images/x.svg"), {})]


def test_create_and_find_items(mdl):
    comp, mask = mdl.new_subsystem("S", ports=["A1", "A2"])
    inner = mdl.create_component("OpenDSS/Fault", parent=comp, name="F1")

    assert mdl.get_item("F1", parent=comp) is inner
    assert mdl.get_item("A1", parent=comp, item_type="port").kind == "port"
    assert mdl.get_item("A1", parent=comp, item_type="component") is None
    assert mdl.get_item("missing", parent=comp) is None
    assert {i.name for i in mdl.get_items(comp)} == {"A1", "A2", "F1"}
    assert mdl.get_fqn(inner) == "S.F1"


def test_auto_names_are_unique(mdl):
    first = mdl.create_component("core/Resistor")
    second = mdl.create_component("core/Resistor")
    assert (first.name, second.name) == ("Resistor1", "Resistor2")


def test_duplicate_explicit_name_raises(mdl):
    mdl.create_component("core/Resistor", name="R")
    with pytest.raises(SchApiException):
        mdl.create_component("core/Resistor", name="R")


def test_mask_is_a_separate_item_whose_parent_is_the_component(mdl):
    comp, mask = mdl.new_subsystem("S")
    assert mask is not comp
    assert mdl.get_mask(comp) is mask
    assert mdl.get_parent(mask) is comp
    assert mdl.get_parent(comp) is None


def test_properties_must_be_seeded_to_be_read_but_writes_create_them(mdl):
    comp, mask = mdl.new_subsystem("S")
    with pytest.raises(SchApiException, match="never set"):
        mdl.get_property_value(mdl.prop(mask, "mode"))

    mdl.set_property_value(mdl.prop(mask, "mode"), "3")
    assert mdl.get_property_value(mdl.prop(mask, "mode")) == "3"
    assert mdl.get_property_disp_value(mdl.prop(mask, "mode")) == "3"

    mdl.seed_disp(mask, mode="Three phase")
    assert mdl.get_property_disp_value(mdl.prop(mask, "mode")) == "Three phase"
    assert mdl.get_property_value(mdl.prop(mask, "mode")) == "3"


def test_connections_between_ports_and_terminals(mdl):
    comp, _ = mdl.new_subsystem("S", ports=["P1", "P2"])
    inner = mdl.create_component("core/Resistor", parent=comp, name="R1")
    p1 = mdl.get_item("P1", parent=comp)
    p2 = mdl.get_item("P2", parent=comp)

    mdl.create_connection(p1, mdl.term(inner, "p_node"))
    mdl.create_connection(mdl.term(inner, "n_node"), p2)

    assert mdl.connections(comp) == [("P1", "R1.p_node"), ("R1.n_node", "P2")]
    assert len(mdl.find_connections(p1)) == 1
    assert len(mdl.find_connections(p1, mdl.term(inner, "p_node"))) == 1
    assert mdl.find_connections(p1, p2) == []
    # Like the real API, get_connected_items rejects ports (components/masks only).
    with pytest.raises(Exception, match="must be a component or mask"):
        mdl.get_connected_items(p1)


def test_connecting_items_from_different_scopes_raises(mdl):
    outer, _ = mdl.new_subsystem("Outer", ports=["P"])
    inner, _ = mdl.new_subsystem("Inner", ports=["Q"], parent=outer)
    with pytest.raises(SchApiException, match="different scopes"):
        mdl.create_connection(mdl.get_item("P", parent=outer), mdl.get_item("Q", parent=inner))


def test_delete_item_removes_its_connections(mdl):
    comp, _ = mdl.new_subsystem("S", ports=["P1", "P2"])
    inner = mdl.create_component("core/Resistor", parent=comp, name="R1")
    mdl.create_connection(mdl.get_item("P1", parent=comp), mdl.term(inner, "p_node"))
    mdl.create_connection(mdl.term(inner, "n_node"), mdl.get_item("P2", parent=comp))

    mdl.delete_item(inner)

    assert mdl.get_item("R1", parent=comp) is None
    assert mdl.connections(comp) == []


def test_component_type_name_and_non_components(mdl):
    comp, _ = mdl.new_subsystem("S", ports=["P"])
    storage = mdl.create_component("OpenDSS/Storage", name="ST")

    assert mdl.get_component_type_name(storage) == "Storage"
    assert mdl.get_component_type_name(comp) == ""  # subsystems report an empty type name
    with pytest.raises(SchApiException):
        mdl.get_component_type_name(mdl.get_item("P", parent=comp))


def test_messages_and_namespace_vars(mdl):
    mdl.info("hello")
    mdl.warning("careful")
    mdl.set_ns_var("simdss_basefreq", 60)

    assert mdl.messages_text("info") == ["hello"]
    assert mdl.messages_text("warning") == ["careful"]
    assert mdl.get_ns_var("simdss_basefreq") == 60
    assert mdl.get_ns_var("unknown") is None


def test_fresh_instances_do_not_share_state():
    a, b = FakeMdl(), FakeMdl()
    a.create_component("core/Resistor", name="R")
    assert b.get_item("R") is None
