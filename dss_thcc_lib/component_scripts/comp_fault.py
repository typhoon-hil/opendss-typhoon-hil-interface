def toggle_inner_fault(mdl, mask_handle, mode="delete"):
    comp_handle = mdl.get_parent(mask_handle)
    inner_fault = mdl.get_item("F1", parent=comp_handle)

    do_delete = inner_fault and mode == "delete"
    do_restore = not inner_fault and mode == "restore"
    if not (do_delete or do_restore):
        # No-op: nothing to change for the current fault/mode combination,
        # so skip the port lookups below.
        return

    a1 = mdl.get_item("A1", parent=comp_handle, item_type="port")
    b1 = mdl.get_item("B1", parent=comp_handle, item_type="port")
    c1 = mdl.get_item("C1", parent=comp_handle, item_type="port")
    a2 = mdl.get_item("A2", parent=comp_handle, item_type="port")
    b2 = mdl.get_item("B2", parent=comp_handle, item_type="port")
    c2 = mdl.get_item("C2", parent=comp_handle, item_type="port")

    if do_delete:
        mdl.delete_item(inner_fault)
        mdl.create_connection(a1, a2)
        mdl.create_connection(b1, b2)
        mdl.create_connection(c1, c2)
    elif do_restore:
        for conn in mdl.find_connections(a1):
            mdl.delete_item(conn)
        for conn in mdl.find_connections(b1):
            mdl.delete_item(conn)
        for conn in mdl.find_connections(c1):
            mdl.delete_item(conn)
        inner_fault = mdl.create_component(
            "core/Grid Fault",
            name="F1",
            parent=comp_handle,
            position=(7736, 7950)
        )
        res = mdl.get_property_value(mdl.prop(comp_handle, "resistance"))
        mdl.set_property_value(mdl.prop(inner_fault, "resistance"), res)
        mdl.create_connection(a1, mdl.term(inner_fault, "A1"))
        mdl.create_connection(b1, mdl.term(inner_fault, "B1"))
        mdl.create_connection(c1, mdl.term(inner_fault, "C1"))
        mdl.create_connection(a2, mdl.term(inner_fault, "A2"))
        mdl.create_connection(b2, mdl.term(inner_fault, "B2"))
        mdl.create_connection(c2, mdl.term(inner_fault, "C2"))


def update_inner_fault(mdl, mask_handle, prop_name, new_value):
    comp_handle = mdl.get_parent(mask_handle)
    type_prop = mdl.prop(mask_handle, "fault_type")
    prop_type = mdl.get_property_value(type_prop)

    if prop_name == "fault_type":
        if new_value == "None":
            toggle_inner_fault(mdl, mask_handle, mode="delete")
        else:
            toggle_inner_fault(mdl, mask_handle, mode="restore")
            inner_fault = mdl.get_item("F1", parent=comp_handle)
            mdl.set_property_value(mdl.prop(inner_fault, prop_name), new_value)
    elif prop_name == "resistance":
        # Three-phase faults (A-B-C[-GND]) fault all 3 phases through
        # parallel branches; scale the per-branch resistance by 3 so the
        # parallel combination matches the user-specified equivalent fault
        # resistance.
        if prop_type in ['A-B-C-GND', 'A-B-C']:
            new_value = str(float(new_value) * 3)
        # Phase-to-phase faults (with or without ground) fault only 2 phases
        # through branches in series; scale the per-branch resistance by 2
        # so the series combination matches the user-specified equivalent
        # fault resistance.
        if prop_type in ['A-B', 'A-C', 'B-C', 'A-B-GND', 'A-C-GND', 'B-C-GND']:
            new_value = str(float(new_value) * 2)
        inner_fault = mdl.get_item("F1", parent=comp_handle)
        if inner_fault:
            mdl.set_property_value(mdl.prop(inner_fault, prop_name), new_value)


def update_inner_gnd(mdl, mask_handle, created_ports):
    comp_handle = mdl.get_parent(mask_handle)
    av_gnd = mdl.get_item("gnd", parent=comp_handle)
    inner_fault = mdl.get_item("F1", parent=comp_handle)
    type_prop = mdl.prop(comp_handle, "fault_type")
    gnd_connection = True if "GND" in mdl.get_property_value(type_prop) else False

    if gnd_connection:
        if not av_gnd:
            av_gnd = mdl.create_component(
                type_name="core/Ground",
                name="gnd",
                parent=comp_handle,
                rotation="up",
                position=(7736, 8142)
            )

        if not mdl.find_connections(mdl.term(av_gnd, "node")):
            mdl.create_connection(mdl.term(av_gnd, "node"), mdl.term(inner_fault, 'GND'))
    else:
        if av_gnd:
            mdl.delete_item(av_gnd)


def mask_dialog_dynamics(mdl, mask_handle, caller_prop_handle=None, init=False):
    pass


def port_dynamics(mdl, mask_handle, caller_prop_handle=None, init=False):
    deleted_ports = []
    created_ports = {}

    return created_ports, deleted_ports


_FAULT_TYPE_ICONS = {
    "A-B-C-GND": 'images/sc_abc-g.svg',
    "A-B-GND": 'images/sc_ab-g.svg',
    "A-C-GND": 'images/sc_ac-g.svg',
    "B-C-GND": 'images/sc_bc-g.svg',
    "A-GND": 'images/sc_a-g.svg',
    "B-GND": 'images/sc_b-g.svg',
    "C-GND": 'images/sc_c-g.svg',
    "A-B-C": 'images/sc_abc.svg',
    "A-B": 'images/sc_ab.svg',
    "A-C": 'images/sc_ac.svg',
    "B-C": 'images/sc_bc.svg',
    "None": 'images/sc_none.svg',
}


def define_icon(mdl, mask_handle):
    type_prop = mdl.prop(mask_handle, "fault_type")
    type = mdl.get_property_value(type_prop)

    icon = _FAULT_TYPE_ICONS.get(type)
    if icon:
        mdl.set_component_icon_image(mask_handle, icon)

