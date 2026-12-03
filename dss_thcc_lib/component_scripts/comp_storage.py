import pathlib
import json
import ast
from dss_thcc_lib.component_scripts import loadshape_store

got_loadshape_points_list = []

x0, y0 = (8192, 8192)

def update_dispatch_mode(mdl, mask_handle):

    dispatch_q = mdl.get_property_disp_value(mdl.prop(mask_handle, "dispatch_q"))
    dispatch_p = mdl.get_property_disp_value(mdl.prop(mask_handle, "dispatch_p"))

    kvar_prop = mdl.prop(mask_handle, "kvar")
    pf_prop = mdl.prop(mask_handle, "pf")

    if dispatch_q == "Constant PF":
        mdl.hide_property(kvar_prop)
        mdl.show_property(pf_prop)
    elif dispatch_q == "Constant kVAr":
        mdl.show_property(kvar_prop)
        mdl.hide_property(pf_prop)
    else:
        mdl.hide_property(kvar_prop)
        mdl.hide_property(pf_prop)

    charge_trigger_prop = mdl.prop(mask_handle, "chargetrigger")
    discharge_trigger_prop = mdl.prop(mask_handle, "dischargetrigger")
    pct_charge_prop = mdl.prop(mask_handle, "pct_charge")
    pct_discharge_prop = mdl.prop(mask_handle, "pct_discharge")

    if dispatch_p == "Default":
        mdl.show_property(charge_trigger_prop)
        mdl.show_property(discharge_trigger_prop)
        mdl.show_property(pct_charge_prop)
        mdl.show_property(pct_discharge_prop)
    elif dispatch_p == "Follow":
        mdl.hide_property(charge_trigger_prop)
        mdl.hide_property(discharge_trigger_prop)
        mdl.hide_property(pct_charge_prop)
        mdl.hide_property(pct_discharge_prop)

def calculate_kva(mdl, mask_handle):
    kva_prop = mdl.prop(mask_handle, "kva")
    dispatch_q_prop = mdl.prop(mask_handle, "dispatch_q")
    dispatch_q = mdl.get_property_value(dispatch_q_prop)
    kwrated_prop = mdl.prop(mask_handle, "kwrated")
    kwrated = mdl.get_property_value(kwrated_prop)
    pf_prop = mdl.prop(mask_handle, "pf")
    pf = mdl.get_property_value(pf_prop)
    kvar_prop = mdl.prop(mask_handle, "kvar")
    kvar = mdl.get_property_value(kvar_prop)

    if dispatch_q == "Unit PF":
        kva = kwrated
    elif dispatch_q == "Constant PF":
        kva = float(kwrated) / float(pf)
    elif dispatch_q == "Constant kVAr":
        kva = (float(kwrated) ** 2 + float(kvar) ** 2) ** 0.5

    mdl.set_property_value(kva_prop, str(kva))


def update_dispatch_int_comp(mdl, mask_handle):

    comp_handle = mdl.get_parent(mask_handle)

    dispatch_p_dict = {"Default": "1", "Follow": "2"}
    dispatch_q_dict = {"Unit PF": "1", "Constant PF": "2", "Constant kVAr": "3"}

    dispatch_int_dict = {"11": "1", "12": "2", "13": "3", "21": "4", "22": "5", "23": "6"}

    dispatch_p_prop = mdl.prop(comp_handle, "dispatch_p")
    dispatch_p = mdl.get_property_value(dispatch_p_prop)

    dispatch_q_prop = mdl.prop(comp_handle, "dispatch_q")
    dispatch_q = mdl.get_property_value(dispatch_q_prop)

    dispatch_int = dispatch_int_dict.get(dispatch_p_dict[dispatch_p]+dispatch_q_dict[dispatch_q])

    dispatch_int_comp = mdl.get_item("Dispatch Mode Integer", parent=comp_handle)
    mdl.set_property_value(mdl.prop(dispatch_int_comp, "dispatch_mode_int"), dispatch_int)

def update_mode_int_comp(mdl, mask_handle):

    comp_handle = mdl.get_parent(mask_handle)

    mode_prop = mdl.prop(mask_handle, "T_mode")
    ls_calculator_comp = mdl.get_item("Loadshape Point Calculator", parent=comp_handle)
    mode_int_comp = mdl.get_item("mode_int", parent=ls_calculator_comp)

    # mode_int property handler
    mode_int_value_prop = mdl.prop(mode_int_comp, "value")

    # Get mode
    mode = mdl.get_property_value(mode_prop)

    # Save new value
    if mode == "Loadshape index":
        mdl.set_property_value(mode_int_value_prop, "0")
    elif mode == "Time":
        mdl.set_property_value(mode_int_value_prop, "1")


def load_loadshape(mdl, container_handle):
    import os

    import dss_thcc_lib.gui_scripts.load_object as load_obj

    # Find objects file
    mdlfile = mdl.get_model_file_path()
    mdlfile_name = pathlib.Path(mdlfile).stem
    mdlfile_folder = pathlib.Path(mdlfile).parents[0]
    mdlfile_target_folder = mdlfile_folder.joinpath(mdlfile_name + ' Target files')
    dss_folder_path = pathlib.Path(mdlfile_target_folder).joinpath('dss')
    fname = os.path.join(dss_folder_path, 'data', 'general_objects.json')

    loadshape_name_prop = mdl.prop(container_handle, "loadshape_name")
    loadshape_name = mdl.get_property_disp_value(loadshape_name_prop)
    loadshape_name = "" if loadshape_name == "-" else loadshape_name

    obj_type = "LoadShape"

    try:
        with open(fname, 'r') as f:
            obj_dicts = json.load(f)
    except FileNotFoundError:
        obj_dicts = None

    if obj_dicts:
        new_load_window = load_obj.LoadObject(mdl, obj_type, obj_dicts=obj_dicts, starting_object=loadshape_name)
    else:
        new_load_window = load_obj.LoadObject(mdl, obj_type)

    if new_load_window.exec():

        selected_object = new_load_window.selected_object

        obj_dicts = new_load_window.obj_dicts

        # Property handles
        loadshape_prop = mdl.prop(container_handle, "loadshape")
        loadshape_prop_int = mdl.prop(container_handle, "loadshape_int")
        loadshape_time_range_prop = mdl.prop(container_handle, "T_Ts")
        useactual_prop = mdl.prop(container_handle, "useactual")
        loadshape_from_file_prop = mdl.prop(container_handle, "loadshape_from_file")
        loadshape_from_file_path_prop = mdl.prop(container_handle, "loadshape_from_file_path")
        loadshape_from_file_header_prop = mdl.prop(container_handle, "loadshape_from_file_header")
        loadshape_from_file_column_prop = mdl.prop(container_handle, "loadshape_from_file_column")

        selected_obj_dict = obj_dicts.get("loadshapes").get(selected_object)
        loadshape_name = selected_object

        useactual = selected_obj_dict.get("useactual")
        loadshape_from_file = selected_obj_dict.get("csv_file") == "True"
        loadshape_from_file_path = selected_obj_dict.get("csv_path")
        loadshape_from_file_header = selected_obj_dict.get("headers")
        loadshape_from_file_column = selected_obj_dict.get("column")

        selected_obj_dict = obj_dicts.get("loadshapes").get(selected_object)

        npts = selected_obj_dict.get("npts")
        if npts:
            npts = ast.literal_eval(npts)
        hour = selected_obj_dict.get("hour")
        if hour:
            hour = ast.literal_eval(hour)
        interval = selected_obj_dict.get("interval")
        if interval:
            interval = ast.literal_eval(interval)

        if not loadshape_from_file:
            loadshape = selected_obj_dict.get("mult")
        else:
            selected_obj_dict.update({"loadshape_name": selected_object})
            loadshape = str(read_loadshape_from_json(mdl, container_handle, reload_dict=selected_obj_dict))

        if loadshape:
            loadshape = ast.literal_eval(loadshape)

            if interval == 0:  # Check hour points
                if hour:
                    loadshape = loadshape[:npts]
                else:
                    mdl.info("interval property is zero, but hour property is not defined")
            else:
                loadshape = loadshape[:npts]

            mdl.set_property_disp_value(loadshape_prop, str(loadshape))

        mdl.set_property_disp_value(loadshape_name_prop, str(loadshape_name))
        mdl.set_property_disp_value(loadshape_prop_int, str(interval))
        mdl.set_property_disp_value(loadshape_from_file_prop, str(loadshape_from_file))
        mdl.set_property_disp_value(useactual_prop, useactual)
        if interval == 0:
            if hour:
                mdl.set_property_disp_value(loadshape_time_range_prop, str(hour))
        else:
            time_range_str = f"[{', '.join(str(interval * n) for n in range(1, len(loadshape) + 1))}]"
            mdl.set_property_disp_value(loadshape_time_range_prop, time_range_str)
        mdl.set_property_disp_value(loadshape_from_file_path_prop, str(loadshape_from_file_path))
        mdl.set_property_disp_value(loadshape_from_file_header_prop, str(loadshape_from_file_header))
        mdl.set_property_disp_value(loadshape_from_file_column_prop, str(loadshape_from_file_column))

def get_all_circuit_storages(mdl, mask_handle, parent_comp=None):
    component_list = []
    if parent_comp:  # Component inside a subsystem (recursive function)
        all_components = mdl.get_items(parent_comp)
    else:  # Top level call
        all_components = mdl.get_items()

    for comp in all_components:
        try:
            type_name = mdl.get_component_type_name(comp)
            if type_name and type_name == "Storage":
                component_list.append(comp)
            elif not type_name:  # Component is a subsystem
                component_list.extend(get_all_circuit_storages(mdl, mdl.get_mask(comp), parent_comp=comp))
        except Exception as e:
            # Some components (such as ports and connections) cannot be used with
            # get_component_type_name
            mdl.info(f"get_all_circuit_storages: skipping component that could not be inspected: {e}")
    # Return the list of component handles
    return component_list

def verify_time_loadshape_sizes(mdl, mask_handle, caller=None):
    import ast

    comp_handle = mdl.get_parent(mask_handle)
    comp_name = mdl.get_name(comp_handle)

    loadshape_prop = mdl.prop(mask_handle, "loadshape")
    time_prop = mdl.prop(mask_handle, "T_Ts")
    loadshape = mdl.get_property_value(loadshape_prop)

    time_list = ast.literal_eval(mdl.get_property_value(time_prop))
    ls_list = ast.literal_eval(loadshape)

    # Verify matching sizes
    mode = mdl.get_property_value(mdl.prop(mask_handle, "T_mode"))
    if mode == "Time" and time_list and ls_list:
        # The time vector and the loadshape must be the same size
        if not len(ls_list) == len(time_list):
            min_points = min(len(time_list), len(ls_list))
            warning_msg = (f"The number of points of the time range property "
                           f"({len(time_list)}) and of the loadshape "
                           f"({len(ls_list)}) must be equal for correct operation. "
                           f"HIL simulation will use the first {min_points} points.")
            mdl.warning(warning_msg, context=mask_handle)
            if caller == "pre_compile":
                if len(time_list) > len(ls_list):
                    mdl.set_property_value(time_prop, time_list[:min_points])
                elif len(time_list) < len(ls_list):
                    mdl.set_property_value(loadshape_prop, ls_list[:min_points])

def time_loadshape_preprocessing(mdl, mask_handle):

    verify_time_loadshape_sizes(mdl, mask_handle, caller="pre_compile")

    loadshape_prop = mdl.prop(mask_handle, "loadshape")
    loadshape = mdl.get_property_value(loadshape_prop)

    ls_list = ast.literal_eval(loadshape)
    ls_n_prop = mdl.prop(mask_handle, "loadshape_n_points")
    mdl.set_property_value(ls_n_prop, len(ls_list))

def restore_all_storages_points(mdl, mask_handle):
    global got_loadshape_points_list

    # Return all components (including inside subsystems)
    all_storages = get_all_circuit_storages(mdl, mask_handle)
    got_loadshape_points_list = []
    for storage in all_storages:
        if storage not in got_loadshape_points_list:
            storage_mask_handle = mdl.get_mask(storage)
            read_loadshape_from_json(mdl, storage_mask_handle)

def read_loadshape_from_json(mdl, mask_handle, reload_dict=None):
    """Syncs the component's LoadShape with the General Objects store (loadshape_store)."""
    return loadshape_store.read_loadshape_from_json(
        mdl, mask_handle, reload_dict=reload_dict, read_disp_values=True, seen=got_loadshape_points_list)

def toggle_frequency_prop(mdl, mask_handle):
    frequency_prop = mdl.prop(mask_handle, "baseFreq")
    global_frequency_prop = mdl.prop(mask_handle, "global_basefreq")
    use_global = mdl.get_property_disp_value(global_frequency_prop)

    if use_global:
        if "simdss_basefreq" in mdl.get_ns_vars():
            mdl.set_property_value(frequency_prop, mdl.get_ns_var("simdss_basefreq"))
            mdl.hide_property(frequency_prop)
        else:
            mdl.set_property_disp_value(global_frequency_prop, False)
            mdl.info("Add a SimDSS component to define the global frequency value.")
    else:
        mdl.show_property(frequency_prop)


def update_frequency_property(mdl, mask_handle, init=False):

    frequency_prop = mdl.prop(mask_handle, "baseFreq")
    global_frequency_prop = mdl.prop(mask_handle, "global_basefreq")
    use_global = mdl.get_property_value(global_frequency_prop)

    if init:
        mdl.hide_property(frequency_prop)
    else:
        if use_global:
            if "simdss_basefreq" in mdl.get_ns_vars():
                mdl.set_property_value(frequency_prop, mdl.get_ns_var("simdss_basefreq"))
            else:
                mdl.set_property_value(global_frequency_prop, False)
        toggle_frequency_prop(mdl, mask_handle)

def port_dynamics(mdl, mask_handle, caller_prop_handle=None, init=False):
    # Intentional placeholder: Storage has no dynamic ports; kept for interface
    # consistency with other components that call port_dynamics.
    return {}, []

def define_icon(mdl, mask_handle):
    mdl.set_component_icon_image(mask_handle, "images/storage.svg")
