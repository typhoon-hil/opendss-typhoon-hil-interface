# Importer round trip for capacitors and reactors in every connection type:
# series (with and without node numbers), grounded wye and delta, 3- and 1-phase.
import pytest
import os
from pathlib import Path
from tests import utils

# Name of this test file
test_file_name = Path(__file__).stem
# Folder where this file is located
current_test_dir = Path(__file__).parent
# Folder where the importer output TSE file are placed
importer_output_dir = current_test_dir.joinpath("importer_output")
# e.g.: path_and_file = ("path/to/this/directory", "test_single_phase_contactor")
parent_dir_path_and_filename = (current_test_dir, test_file_name)

# Cleanup files
clean_files = {
    "tpt_out": importer_output_dir.joinpath(f"{test_file_name} Target files", "dss", f"{test_file_name}_master.dss"),
    "tse_out": importer_output_dir.joinpath(f"{test_file_name}.tse")
}

# Elements whose terminal-1 phase-A current must survive the DSS -> TSE -> DSS round trip
compared_elements = [
    ("Line", "l1"),
    ("Capacitor", "cser"),      # series, bus2 without node numbers
    ("Line", "l2"),
    ("Reactor", "rser"),        # series, bus2 with node numbers
    ("Capacitor", "cshunt"),    # grounded wye
    ("Reactor", "rdelta"),      # delta
    ("Capacitor", "c1ph"),      # 1-phase grounded wye (kv line-to-neutral)
    ("Reactor", "r1ph"),        # 1-phase grounded wye (kv line-to-neutral)
    ("Capacitor", "c1ser"),     # 1-phase series
    ("Reactor", "r1ser"),       # 1-phase series
]


@pytest.mark.pre_cleanup
@pytest.mark.parametrize("pre_cleanup", [clean_files], indirect=True)
def test_clean(pre_cleanup):
    assert pre_cleanup


# DSS file import test
@pytest.mark.importing
@pytest.mark.parametrize("import_tpt_model", [parent_dir_path_and_filename], indirect=True)
def test_import_tpt_model(import_tpt_model):
    output_path = import_tpt_model
    assert os.path.isfile(output_path)


# Conversion test
@pytest.mark.importing
@pytest.mark.parametrize("convert_to_tpt", [(importer_output_dir, test_file_name)], indirect=True)
def test_conversion_to_tpt(reload_hil_libraries, convert_to_tpt):
    output_path = convert_to_tpt
    assert os.path.isfile(output_path)


# Specific test for this file
@pytest.mark.importing
def test_compare_dss_results():
    # Currents from the original DSS model
    assert utils.compile_dss_model(str(current_test_dir.joinpath(f"{test_file_name}.dss"))) == ''
    original = {
        (cls, name): utils.get_element_currents(elem_name=name, elem_class=cls)["term1"]["mag_1"]
        for cls, name in compared_elements
    }

    # Currents from the imported-then-converted DSS model
    converted_dss = importer_output_dir.joinpath(f"{test_file_name} Target files", "dss",
                                                 f"{test_file_name}_master.dss")
    utils.compile_dss_model(str(converted_dss))
    for cls, name in compared_elements:
        converted = utils.get_element_currents(elem_name=name, elem_class=cls)["term1"]["mag_1"]
        with pytest.assume:
            # 0.5% error tolerance
            assert abs(converted - original[(cls, name)]) <= 0.005 * abs(original[(cls, name)]), \
                f"{cls}.{name}: original {original[(cls, name)]:.3f} A, converted {converted:.3f} A"
