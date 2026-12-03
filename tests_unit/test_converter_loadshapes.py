"""tse_to_opendss: LoadShapes come from the model's components, not from the General Objects store.

Load, Generator, PV system and Storage reference a LoadShape by loadshape_name and carry a copy
of its points and settings. The converter used to instantiate LoadShapes from the machine-local
general_objects.json; its fallback for a missing entry crashed. Now the first component using a
name defines it, components sharing it must match, and the store is kept in sync.
"""
import json
from types import SimpleNamespace

import pytest

from tse_to_opendss.conversion import output_functions as of
from tse_to_opendss.conversion.default_mapping.component_classes.base import Circuit
from tse_to_opendss.conversion.default_mapping.component_classes.load import Load


def shape_props(name="Daily", points="[0.5, 0.75, 1.0, 0.25]", **extra):
    props = {"loadshape_name": name, "loadshape": points, "loadshape_int": "1", "useactual": "False",
             "loadshape_from_file": "False", "loadshape_from_file_path": "",
             "loadshape_from_file_header": "False", "loadshape_from_file_column": "1"}
    props.update(extra)
    return props


@pytest.fixture
def circuit(tmp_path):
    return Circuit("feeder", {"dss_data_path": tmp_path, "sim_mode": "Time Series"})


def component(circuit, name):
    return SimpleNamespace(circuit=circuit, name=name, created_instances_list=[])


def store(circuit):
    return json.loads(circuit.simulation_parameters["dss_data_path"].joinpath("general_objects.json").read_text())


def test_entry_and_opendss_properties_from_points():
    entry = of.loadshape_store_entry(shape_props())
    assert entry["npts"] == "4" and entry["mult"] == "[0.5, 0.75, 1.0, 0.25]" and entry["csv_file"] == "False"
    props = of.loadshape_dss_properties(entry)
    # Blank values, the interval unit and the CSV settings are not OpenDSS properties of a points shape
    assert props == {"npts": "4", "mult": "[0.5, 0.75, 1.0, 0.25]", "interval": "1", "useactual": "False"}


def test_opendss_properties_from_a_csv_file():
    entry = of.loadshape_store_entry(shape_props(loadshape_from_file="True", loadshape_from_file_path="C:/p.csv",
                                                 loadshape_from_file_header="True", loadshape_from_file_column="2"))
    assert entry["mult"] == "[]"
    assert of.loadshape_dss_properties(entry)["mult"] == "(file='C:/p.csv', header=yes, col=2)"


def test_minute_interval_is_translated():
    entry = dict(of.loadshape_store_entry(shape_props()), interval_unit="m", interval="15")
    props = of.loadshape_dss_properties(entry)
    assert props["minterval"] == "15" and "interval" not in props


def test_first_component_defines_the_shape_and_replaces_a_stale_store_entry(circuit):
    stale = of.loadshape_store_entry(shape_props(points="[9, 9, 9, 9]"))
    circuit.simulation_parameters["dss_data_path"].joinpath("general_objects.json").write_text(
        json.dumps({"linecodes": {"CONFIG_601": {}}, "loadshapes": {"daily": stale}}))
    load = component(circuit, "Load1")

    of.register_model_loadshape(load, shape_props())

    (shape,) = load.created_instances_list
    assert shape.type == "LOADSHAPE" and shape.name == "Daily"
    assert shape.dss_properties["mult"] == "[0.5, 0.75, 1.0, 0.25]"
    saved = store(circuit)
    assert list(saved["loadshapes"]) == ["Daily"] and saved["loadshapes"]["Daily"]["mult"] == "[0.5, 0.75, 1.0, 0.25]"
    assert saved["linecodes"] == {"CONFIG_601": {}}


def test_components_sharing_a_shape_define_it_once(circuit):
    first, second = component(circuit, "Load1"), component(circuit, "PV1")
    of.register_model_loadshape(first, shape_props())
    of.register_model_loadshape(second, shape_props(points="[0.50, 0.75, 1, 0.25]"))
    assert len(first.created_instances_list) == 1 and second.created_instances_list == []


def test_components_sharing_a_shape_with_different_points_stop_the_conversion(circuit):
    of.register_model_loadshape(component(circuit, "Load1"), shape_props())
    with pytest.raises(Exception, match=r"Load1 and Gen1 both use LoadShape Daily.*mult"):
        of.register_model_loadshape(component(circuit, "Gen1"), shape_props(points="[1, 1, 1, 1]"))


def test_component_without_a_shape_name_defines_nothing(circuit):
    load = component(circuit, "Load1")
    of.register_model_loadshape(load, shape_props(name=""))
    assert load.created_instances_list == [] and circuit.model_loadshapes == {}


@pytest.mark.parametrize("mode, created", [("Time Series", 1), ("Constant", 0)])
def test_load_defines_its_shape_only_in_time_series(circuit, mode, created):
    # Regression: this path read a missing "<name>_PROFILE" key and wrote the JSON incorrectly.
    load = component(circuit, "Load1")
    Load.extra_conversion_steps(load, dict(shape_props(), Pow_ref_s=mode), None)
    assert len(load.created_instances_list) == created


def test_saved_loadshapes_are_not_instantiated_from_the_store(circuit):
    circuit.simulation_parameters["dss_data_path"].joinpath("general_objects.json").write_text(
        json.dumps({"loadshapes": {"Daily": of.loadshape_store_entry(shape_props())}}))
    model = SimpleNamespace(components=[SimpleNamespace(properties={"loadshape_name": SimpleNamespace(value="Daily")})])
    of.create_general_objects_from_saved_json(model, circuit)
    assert circuit.components == []
