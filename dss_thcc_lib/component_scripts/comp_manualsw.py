def _swap_circuit(mdl, comp_handle, phase, remove_prefix, add_prefix, add_type):
    """Delete the `remove_prefix_{phase}` component (if present) and, if the
    `add_prefix_{phase}` component doesn't already exist, create it as
    `add_type` at the removed component's position and wire it between the
    phase's two ports. With nothing to replace, Control Center picks the position."""
    position = None
    remove_comp = mdl.get_item(f"{remove_prefix}_{phase}", parent=comp_handle)
    if remove_comp:
        position = mdl.get_position(remove_comp)
        mdl.delete_item(remove_comp)

    add_comp = mdl.get_item(f"{add_prefix}_{phase}", parent=comp_handle)
    if not add_comp:
        add_comp = mdl.create_component(add_type, parent=comp_handle,
                                        name=f"{add_prefix}_{phase}",
                                        position=position)
        mdl.set_property_value(mdl.prop(add_comp, "circuit_connector"), "true")

        port1 = mdl.get_item(f"{phase}1", parent=comp_handle, item_type="port")
        port2 = mdl.get_item(f"{phase}2", parent=comp_handle, item_type="port")
        mdl.create_connection(port1, mdl.term(add_comp, "p_node"))
        mdl.create_connection(mdl.term(add_comp, "n_node"), port2)


def update_inner_structure(mdl, mask_handle, new_value):
    comp_handle = mdl.get_parent(mask_handle)

    # new_value -> True = Short Circuit; False = Open Circuit
    for phase in ["A", "B", "C"]:
        if new_value:
            _swap_circuit(mdl, comp_handle, phase, "OC", "SC", "Short Circuit")
        else:
            _swap_circuit(mdl, comp_handle, phase, "SC", "OC", "Open Circuit")


def define_icon(mdl, mask_handle):
    switch_is_closed = mdl.get_property_value(mdl.prop(mask_handle, "switch_status"))
    if switch_is_closed:
        mdl.set_component_icon_image(mask_handle, 'images/switch_closed_3ph.svg')
    else:
        mdl.set_component_icon_image(mask_handle, 'images/switch_open_3ph.svg')
