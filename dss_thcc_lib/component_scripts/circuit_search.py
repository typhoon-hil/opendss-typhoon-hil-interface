"""Finding components of given types in a schematic, including inside subsystems.

Shared by comp_load.get_all_circuit_loads, comp_storage.get_all_circuit_storages and
comp_simdss.get_all_dss_elements.
"""


def find_components(mdl, type_names, enabled_only=False, parent_comp=None):
    """
    Handles of the components whose type name is in type_names, searched from the top level
    (or from parent_comp) down through all subsystems.

    :param enabled_only: skip disabled components (subsystems are searched either way).
    """
    component_list = []
    if parent_comp:  # Component inside a subsystem (recursive call)
        all_components = mdl.get_items(parent_comp)
    else:  # Top level call
        all_components = mdl.get_items()

    for comp in all_components:
        try:
            type_name = mdl.get_component_type_name(comp)
            if type_name and type_name in type_names and (not enabled_only or mdl.is_enabled(comp)):
                component_list.append(comp)
            elif not type_name:  # Component is a subsystem
                component_list.extend(find_components(mdl, type_names, enabled_only, parent_comp=comp))
        except Exception:
            # Some items (such as ports and connections) cannot be used with get_component_type_name
            pass
    return component_list
