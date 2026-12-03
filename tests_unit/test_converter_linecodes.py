"""tse_to_opendss: LineCodes come from the model's lines, not from the General Objects store.

Lines share LineCodes by name; each line carries a copy of the code's per-length matrices.
The converter used to take a code from the machine-local general_objects.json once the
name existed there, ignoring the model, so a fixed line code in a model never reached
OpenDSS. Now the first line using a code defines it, lines sharing it must match, and the
store is kept in sync for the LineCode dialog.
"""
import json
from types import SimpleNamespace

import pytest

from tse_to_opendss.conversion import output_functions
from tse_to_opendss.conversion.default_mapping.component_classes.base import Circuit
from tse_to_opendss.conversion.default_mapping.component_classes.line import Line, linecode_differences

R = "[0.2153 0.0969 0.0982 | 0.0969 0.2097 0.0954 | 0.0982 0.0954 0.2121]"
X = "[0.6325 0.3117 0.2632 | 0.3117 0.6511 0.2392 | 0.2632 0.2392 0.643]"
C = "[10.3836 -3.2896 -2.076 | -3.2896 9.823 -1.2225 | -2.076 -1.2225 9.2938]"


def line_props(name="CONFIG_601", rmatrix=R, xmatrix=X, cmatrix=C):
    return {"input_type": "LineCode", "obj_mode": "matrix", "selected_object": name, "phases": "3",
            "rmatrix": rmatrix, "xmatrix": xmatrix, "cmatrix": cmatrix}


@pytest.fixture
def circuit(tmp_path):
    return Circuit("feeder", {"dss_data_path": tmp_path})


def convert_line(circuit, line_name, props):
    line = SimpleNamespace(circuit=circuit, name=line_name, created_instances_list=[])
    Line.extra_conversion_steps(line, props, None)
    return line.created_instances_list


def stored(circuit):
    return json.loads(circuit.simulation_parameters["dss_data_path"].joinpath("general_objects.json").read_text())


def test_differences_compare_numbers_not_text():
    assert linecode_differences({"rmatrix": "[0.1 0.2 | 0.2 0.1]"}, {"rmatrix": "[0.10  0.2|0.2 0.1]"}) == []
    assert linecode_differences({"rmatrix": "[0.1 0.2]", "mode": "matrix"},
                                {"rmatrix": "[0.1 0.3]", "mode": "symmetrical"}) == ["mode", "rmatrix"]


def test_first_line_defines_the_code_and_replaces_a_stale_store_entry(circuit):
    # A stale entry (old X13, different case) must not win over the model.
    stale = dict(line_props(), xmatrix="[0.6325 0.3117 0.0982 | 0.3117 0.6511 0.2392 | 0.0982 0.2392 0.643]")
    circuit.simulation_parameters["dss_data_path"].joinpath("general_objects.json").write_text(
        json.dumps({"loadshapes": {"Default": {}}, "linecodes": {"config_601": stale}}))

    created = convert_line(circuit, "Line_650632", line_props())

    assert [c.type for c in created] == ["LINECODE"]
    assert "0.2632" in created[0].dss_properties["xmatrix"]
    saved = stored(circuit)
    assert list(saved["linecodes"]) == ["CONFIG_601"] and saved["linecodes"]["CONFIG_601"]["xmatrix"] == X
    assert saved["loadshapes"] == {"Default": {}}  # other objects untouched


def test_lines_sharing_a_code_define_it_once(circuit):
    assert len(convert_line(circuit, "Line_650632", line_props())) == 1
    assert convert_line(circuit, "Line_632671", line_props(rmatrix=R.replace("0.2153", "0.21530"))) == []


def test_lines_sharing_a_code_with_different_values_stop_the_conversion(circuit):
    convert_line(circuit, "Line_650632", line_props())
    with pytest.raises(Exception, match=r"Line_650632 and Line_671680 both use LineCode CONFIG_601.*xmatrix"):
        convert_line(circuit, "Line_671680", line_props(xmatrix=X.replace("0.2632", "0.0982")))


def test_saved_linecodes_are_not_instantiated_from_the_store(circuit):
    circuit.simulation_parameters["dss_data_path"].joinpath("general_objects.json").write_text(
        json.dumps({"linecodes": {"CONFIG_601": line_props()}}))
    model = SimpleNamespace(components=[SimpleNamespace(properties={"selected_object": SimpleNamespace(value="CONFIG_601")})])

    output_functions.create_general_objects_from_saved_json(model, circuit)

    assert circuit.components == []
