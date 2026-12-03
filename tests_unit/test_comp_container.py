"""comp_container dispatch tables: every identifier resolves, unknown ones fail loudly.

Resolving an identifier imports the target module, so this also acts as an import
check for all 13 component scripts and 13 container scripts.
"""
import pytest

from dss_thcc_lib.component_scripts import comp_container

# identifier -> (component script, container script)
DISPATCH = {
    "Vsource": ("comp_vsource", "vsource_container"),
    "Line": ("comp_line", "line_container"),
    "Load": ("comp_load", "load_container"),
    "Capacitor Bank": ("comp_capacitor", "capacitor_bank_container"),
    "Controlled Switch": ("comp_ctrlsw", "controlled_switch_container"),
    "Fault": ("comp_fault", "fault_container"),
    "Isource": ("comp_isource", "isource_container"),
    "Three-Phase Transformer": ("comp_tptransf", "three_phase_transformer_container"),
    "Single-Phase Transformer": ("comp_sptransf", "single_phase_transformer_container"),
    "Generator": ("comp_generator", "generator_container"),
    "Storage": ("comp_storage", "storage_container"),
    "VSConverter": ("comp_vsc", "vsconverter_container"),
    "Reactor": ("comp_reactor", "reactor_container"),
}


def container_mask(mdl, identifier, mask_type=None):
    _, mask = mdl.new_subsystem("Container")
    mdl.seed(mask, dss_container_comp_identifier=identifier)
    mdl.seed_disp(mask, dss_container_comp_identifier=identifier)
    if mask_type is not None:
        mdl.seed_disp(mask, dss_container_mask_type=mask_type)
    return mask


@pytest.mark.parametrize("identifier", DISPATCH)
def test_pick_comp_script_on_init(mdl, identifier):
    module = comp_container.pick_comp_script(mdl, container_mask(mdl, identifier), "init")
    assert module.__name__ == f"dss_thcc_lib.component_scripts.{DISPATCH[identifier][0]}"


@pytest.mark.parametrize("identifier", DISPATCH)
def test_pick_comp_script_on_apply_button_uses_the_mask_type_property(mdl, identifier):
    mask = container_mask(mdl, identifier="ignored-on-apply", mask_type=identifier)
    module = comp_container.pick_comp_script(mdl, mask, "apply_button")
    assert module.__name__.endswith(DISPATCH[identifier][0])


@pytest.mark.parametrize("identifier", DISPATCH)
def test_pick_contained_comp_calls(mdl, identifier):
    module = comp_container.pick_contained_comp_calls(mdl, container_mask(mdl, identifier))
    assert module.__name__ == f"dss_thcc_lib.component_scripts.container.{DISPATCH[identifier][1]}"


def test_unknown_identifier_raises_a_clear_error_in_pick_comp_script(mdl):
    # Regression: this used to fail later with an opaque UnboundLocalError.
    with pytest.raises(ValueError, match="Unknown DSS container identifier: 'Nope'"):
        comp_container.pick_comp_script(mdl, container_mask(mdl, "Nope"), "init")


def test_unknown_identifier_raises_a_clear_error_in_pick_contained_comp_calls(mdl):
    with pytest.raises(ValueError, match="Unknown DSS container identifier: 'Nope'"):
        comp_container.pick_contained_comp_calls(mdl, container_mask(mdl, "Nope"))
