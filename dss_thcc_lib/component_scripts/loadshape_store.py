"""LoadShape points of Load, Generator, PV system, Storage and VS converter components, kept in
sync with the General Objects store (<model> Target files/dss/data/general_objects.json).

Shared by comp_load, comp_pvsystem and comp_storage, which each keep a thin
read_loadshape_from_json wrapper (the .tlib scripts call it on the component's own module).
"""
import ast
import json
import pathlib

import pandas as pd


def build_loadshape_dict(current_points, interval, useactual, loadshape_from_file, loadshape_from_file_path,
                         loadshape_from_file_header, loadshape_from_file_column, mult=None):
    """
    Builds the general_objects.json entry for a LoadShape.

    :param mult: explicit "mult" value; when omitted, defaults to str(current_points) (the common case).
    """
    return {
        "npts": str(len(current_points)),
        "mult": mult if mult is not None else str(current_points),
        "interval": interval,
        "interval_unit": "h",
        "hour": "",
        "useactual": str(useactual),
        "csv_file": str(loadshape_from_file),
        "csv_path": loadshape_from_file_path,
        "headers": str(loadshape_from_file_header),
        "column": loadshape_from_file_column
    }


def read_loadshape_from_json(mdl, mask_handle, reload_dict=None, read_disp_values=False, seen=None):
    """
    Syncs a component's LoadShape with the General Objects store and returns its points.

    The component keeps its own points and the store is updated from them; the store fills the
    component only when it has no points (older models) or a shape was picked from the library
    (reload_dict). A CSV-sourced shape is read from its file.

    :param read_disp_values: read loadshape, useactual, loadshape_int and loadshape_name as display
        values (PV system, Storage) instead of property values (Load).
    :param seen: the caller's list of component handles already synced; this one is appended.
    """
    get_value = mdl.get_property_disp_value if read_disp_values else mdl.get_property_value

    comp_handle = mdl.get_parent(mask_handle)

    try:
        current_points = ast.literal_eval(get_value(mdl.prop(mask_handle, "loadshape")))
    except Exception:
        current_points = []
    useactual = get_value(mdl.prop(mask_handle, "useactual"))
    interval = get_value(mdl.prop(mask_handle, "loadshape_int"))

    if not reload_dict:
        loadshape_name = get_value(mdl.prop(mask_handle, "loadshape_name"))
        loadshape_from_file = mdl.get_property_value(mdl.prop(mask_handle, "loadshape_from_file")) == "True"
        loadshape_from_file_header = mdl.get_property_value(
            mdl.prop(mask_handle, "loadshape_from_file_header")) == "True"
        loadshape_from_file_column = mdl.get_property_value(mdl.prop(mask_handle, "loadshape_from_file_column"))
        loadshape_from_file_path = mdl.get_property_value(mdl.prop(mask_handle, "loadshape_from_file_path"))
    else:
        loadshape_name = reload_dict.get("loadshape_name")
        loadshape_from_file = reload_dict.get("csv_file") == "True"
        loadshape_from_file_header = reload_dict.get("headers") == "True"
        loadshape_from_file_column = reload_dict.get("column")
        loadshape_from_file_path = reload_dict.get("csv_path")

    model_path = pathlib.Path(mdl.get_model_file_path())

    if model_path:
        filename = model_path.stem
        data_folder_path = model_path.parent.joinpath(filename + " Target files").joinpath('dss').joinpath("data")
        general_objects_json = data_folder_path.joinpath("general_objects.json")
        if general_objects_json.is_file():
            with open(general_objects_json, 'r') as f:
                general_objects_dict = json.load(f)
            loadshape_points = general_objects_dict.get("loadshapes", {}).get(loadshape_name, {}).get("mult", [])
            if loadshape_from_file:
                if pathlib.Path(loadshape_from_file_path).is_file():
                    with open(pathlib.Path(loadshape_from_file_path), 'r', encoding='utf-8-sig') as ls_f:
                        if loadshape_from_file_header:
                            table = pd.read_csv(ls_f)
                            table = table.fillna(0)
                        else:
                            table = pd.read_csv(ls_f, header=None)
                            table = table.fillna(0)
                        loadshape_points = list(table.iloc[:, int(loadshape_from_file_column) - 1])
                    mdl.set_property_value(mdl.prop(mask_handle, "loadshape"), loadshape_points)
                    mdl.set_property_disp_value(mdl.prop(mask_handle, "loadshape"), loadshape_points)
                else:
                    mdl.error(f"Could not find the CSV file '{loadshape_from_file_path}'."
                              f" Please edit or choose a new LoadShape.", context=mdl.get_parent(mask_handle))
                if loadshape_name not in general_objects_dict.get("loadshapes"):
                    with open(general_objects_json, 'w') as f:
                        new_loadshape_dict = build_loadshape_dict(
                            current_points, interval, useactual, loadshape_from_file,
                            loadshape_from_file_path, loadshape_from_file_header,
                            loadshape_from_file_column, mult="[]")
                        general_objects_dict.get("loadshapes")[loadshape_name] = new_loadshape_dict
                        f.write(json.dumps(general_objects_dict, indent=4))
            elif not loadshape_points:
                new_loadshape_dict = build_loadshape_dict(
                    current_points, interval, useactual, loadshape_from_file,
                    loadshape_from_file_path, loadshape_from_file_header, loadshape_from_file_column)

                general_objects_dict.get("loadshapes")[loadshape_name] = new_loadshape_dict
                with open(general_objects_json, 'w') as f:
                    f.write(json.dumps(general_objects_dict, indent=4))
            elif reload_dict or not current_points:
                # A shape picked from the library, or a component without points of its own
                # (older models): take the points from the store.
                mdl.set_property_value(mdl.prop(mask_handle, "loadshape"), loadshape_points)
                mdl.set_property_disp_value(mdl.prop(mask_handle, "loadshape"), loadshape_points)
            else:
                # The model wins: keep the component's own shape and update the store from it.
                new_loadshape_dict = build_loadshape_dict(
                    current_points, interval, useactual, loadshape_from_file,
                    loadshape_from_file_path, loadshape_from_file_header, loadshape_from_file_column)
                if general_objects_dict.get("loadshapes", {}).get(loadshape_name) != new_loadshape_dict:
                    general_objects_dict.setdefault("loadshapes", {})[loadshape_name] = new_loadshape_dict
                    with open(general_objects_json, 'w') as f:
                        f.write(json.dumps(general_objects_dict, indent=4))
                loadshape_points = current_points
        else:
            loadshape_points = str(current_points)
            if not data_folder_path.is_dir():
                data_folder_path.mkdir(parents=True)
            with open(general_objects_json, 'w') as f:
                new_loadshape_dict = build_loadshape_dict(
                    current_points, interval, useactual, loadshape_from_file,
                    loadshape_from_file_path, loadshape_from_file_header, loadshape_from_file_column)
                f.write(json.dumps({"loadshapes": {loadshape_name: new_loadshape_dict}}, indent=4))

    if seen is not None and comp_handle not in seen:
        seen.append(comp_handle)

    return loadshape_points
