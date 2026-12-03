"""circuit_search.find_components, shared by get_all_circuit_loads (comp_load),
get_all_circuit_storages (comp_storage) and get_all_dss_elements (comp_simdss)."""
from dss_thcc_lib.component_scripts import comp_load, comp_storage


def build(mdl):
    load = mdl.create_component("OpenDSS/Load", name="LD_TOP")
    storage = mdl.create_component("OpenDSS/Storage", name="ST_TOP")
    sub, _ = mdl.new_subsystem("Group")
    mdl.create_port(name="P", parent=sub)  # ports must be skipped, not crash the walk
    nested_load = mdl.create_component("OpenDSS/Load", parent=sub, name="LD_NESTED")
    disabled_load = mdl.create_component("OpenDSS/Load", name="LD_OFF")
    disabled_load.enabled = False
    return load, storage, nested_load, disabled_load


def test_loads_are_found_at_top_level_and_in_subsystems_enabled_or_not(mdl):
    load, _, nested_load, disabled_load = build(mdl)
    assert sorted(comp_load.get_all_circuit_loads(mdl, None), key=id) == sorted(
        [load, nested_load, disabled_load], key=id)


def test_storages_are_found_without_other_types(mdl):
    _, storage, _, _ = build(mdl)
    assert comp_storage.get_all_circuit_storages(mdl, None) == [storage]
