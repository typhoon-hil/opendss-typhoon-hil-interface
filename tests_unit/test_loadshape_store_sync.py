"""read_loadshape_from_json (comp_load, comp_pvsystem, comp_storage): the model wins over the store.

Opening a Load/Generator/PV/Storage/VS converter dialog, and compiling (Load, PV), used to copy
the points of the machine-local general_objects.json into the component, silently replacing the
shape stored in the model. Now the component keeps its points and the store is updated from it;
only a component without points of its own (older models) is filled from the store.
"""
import json

import pytest

from dss_thcc_lib.component_scripts import comp_load, comp_pvsystem, comp_storage

MODULES = [comp_load, comp_pvsystem, comp_storage]


@pytest.fixture
def store_path(tmp_path):
    data = tmp_path / "feeder Target files" / "dss" / "data"
    data.mkdir(parents=True)
    return data / "general_objects.json"


def component(mdl, points, name="Daily"):
    _, mask = mdl.new_subsystem("Load1")
    values = {"loadshape": points, "useactual": False, "loadshape_int": 1, "loadshape_name": name,
              "loadshape_from_file": "False", "loadshape_from_file_header": "False",
              "loadshape_from_file_column": "1", "loadshape_from_file_path": ""}
    mdl.seed(mask, **values)
    mdl.seed_disp(mask, **values)
    return mask


@pytest.fixture
def mdl_in_tmp(mdl, tmp_path):
    mdl.model_file_path = str(tmp_path / "feeder.tse")
    return mdl


@pytest.mark.parametrize("module", MODULES, ids=lambda m: m.__name__.split(".")[-1])
def test_component_keeps_its_points_and_updates_the_store(mdl_in_tmp, store_path, module):
    store_path.write_text(json.dumps({"loadshapes": {"Daily": {"mult": "[9, 9, 9]", "npts": "3"}}}))
    mask = component(mdl_in_tmp, "[0.5, 1.0, 0.25]")

    module.read_loadshape_from_json(mdl_in_tmp, mask)

    assert mdl_in_tmp.get_property_value(mdl_in_tmp.prop(mask, "loadshape")) == "[0.5, 1.0, 0.25]"
    assert json.loads(store_path.read_text())["loadshapes"]["Daily"]["mult"] == "[0.5, 1.0, 0.25]"


@pytest.mark.parametrize("module", MODULES, ids=lambda m: m.__name__.split(".")[-1])
def test_component_without_points_is_filled_from_the_store(mdl_in_tmp, store_path, module):
    store_path.write_text(json.dumps({"loadshapes": {"Daily": {"mult": "[9, 9, 9]", "npts": "3"}}}))
    mask = component(mdl_in_tmp, "[]")

    module.read_loadshape_from_json(mdl_in_tmp, mask)

    assert mdl_in_tmp.get_property_value(mdl_in_tmp.prop(mask, "loadshape")) == "[9, 9, 9]"


@pytest.mark.parametrize("module", MODULES, ids=lambda m: m.__name__.split(".")[-1])
def test_matching_store_entry_is_not_rewritten(mdl_in_tmp, store_path, module):
    mask = component(mdl_in_tmp, "[0.5, 1.0]")
    module.read_loadshape_from_json(mdl_in_tmp, mask)          # creates the entry
    before = store_path.stat().st_mtime_ns
    module.read_loadshape_from_json(mdl_in_tmp, mask)          # same shape: no write
    assert store_path.stat().st_mtime_ns == before


@pytest.mark.parametrize("module, reads_disp", [(comp_load, False), (comp_pvsystem, True), (comp_storage, True)],
                         ids=["comp_load", "comp_pvsystem", "comp_storage"])
def test_each_component_reads_its_points_from_the_same_source_as_before(mdl_in_tmp, store_path, module, reads_disp):
    # The shared loadshape_store keeps each module's source: Load reads property values,
    # PV system and Storage read display values.
    mask = component(mdl_in_tmp, "[0.1, 0.2]")
    mdl_in_tmp.seed_disp(mask, loadshape="[0.7, 0.8]")
    module.got_loadshape_points_list = []

    points = module.read_loadshape_from_json(mdl_in_tmp, mask)

    assert str(points) == ("[0.7, 0.8]" if reads_disp else "[0.1, 0.2]")
    assert module.got_loadshape_points_list == [mdl_in_tmp.get_parent(mask)]


def test_pv_init_from_store_keeps_the_component_points_but_still_takes_curves(mdl_in_tmp, store_path):
    # Regression: PV dialog open and pre_compile call ini_general_objects_from_json first, which
    # copied the store's LoadShape over the component's points (all PVs sharing a name ended up
    # with one shape). XYCurves and TShapes still come from the store.
    store_path.write_text(json.dumps({
        "xycurves": {"Eff": {"npts": "2", "xarray": "[0, 1]", "yarray": "[0.9, 0.95]"},
                     "PT": {"npts": "2", "xarray": "[0, 100]", "yarray": "[1, 0.8]"}},
        "tshapes": {"Temp": {"npts": "2", "temp": "[25, 35]", "interval": "1"}},
        "loadshapes": {"Daily": {"mult": "[9, 9, 9]", "npts": "3", "interval": "1", "hour": "",
                                 "useactual": "False", "csv_file": "False", "csv_path": "", "headers": "False",
                                 "column": "1"}}}))
    mask = component(mdl_in_tmp, "[0.5, 1.0, 0.25]")
    mdl_in_tmp.seed(mask, xycurve_name_eff="Eff", xycurve_name_cf="PT", tshape_name="Temp", loadshape_hour="",
                    xycurve_npts_eff="1", xycurve_xarray_eff="[0]", xycurve_yarray_eff="[1]",
                    xycurve_npts_cf="1", xycurve_xarray_cf="[0]", xycurve_yarray_cf="[1]",
                    tshape_npts="1", tshape_temp="[0]", tshape_int="1")

    comp_pvsystem.ini_general_objects_from_json(mdl_in_tmp, mask)

    assert mdl_in_tmp.get_property_value(mdl_in_tmp.prop(mask, "loadshape")) == "[0.5, 1.0, 0.25]"
    assert mdl_in_tmp.get_property_value(mdl_in_tmp.prop(mask, "xycurve_yarray_eff")) == "[0.9, 0.95]"
    assert mdl_in_tmp.get_property_value(mdl_in_tmp.prop(mask, "tshape_temp")) == "[25, 35]"
