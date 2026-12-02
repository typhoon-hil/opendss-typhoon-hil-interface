"""Capacitor/Reactor kV convention between the library and OpenDSS.

The library's Kv is line-to-line for every phase count (comp_capacitor.calculate_c and
comp_reactor.calculate_l divide it by sqrt(3) unless the connection is delta). OpenDSS
reads a 1-phase kv as the voltage across the element, so 1-phase non-delta elements
need a sqrt(3) conversion in both directions.
"""
import pytest

from tse_to_opendss.conversion.default_mapping.component_classes.capacitor import Capacitor
from tse_to_opendss.conversion.default_mapping.component_classes.reactor import Reactor

pytest.importorskip("opendssdirect")
from importer.importer_files.components.mask_prop_conversion import _library_kv  # noqa: E402

SQRT3 = 3 ** 0.5
CONVERTERS = [Capacitor, Reactor]


def converted_kv(cls, phases, tp_connection, kv="4.16"):
    tse_properties = {"Kv": kv, "Kvar": "100", "phases": phases,
                      "tp_connection": tp_connection, "global_basefreq": "True"}
    return float(cls.create_new_format_properties_dict(None, tse_properties, None)["kv"])


@pytest.mark.parametrize("cls", CONVERTERS)
@pytest.mark.parametrize("tp_connection", ["Y - Grounded", "Y", "In series"])
def test_converter_gives_opendss_line_to_neutral_kv_for_1_phase(cls, tp_connection):
    # Regression: compared with "Y-grounded", which the combo never holds, so a 1-phase
    # 4.16 kV capacitor went to OpenDSS as 4.16 kV across it (1/3 of the rated kvar).
    assert converted_kv(cls, "1", tp_connection) == pytest.approx(4.16 / SQRT3)


@pytest.mark.parametrize("cls", CONVERTERS)
@pytest.mark.parametrize("phases, tp_connection",
                         [("3", "Y - Grounded"), ("3", "Δ"), ("2", "In series"), ("1", "Δ")])
def test_converter_keeps_kv_otherwise(cls, phases, tp_connection):
    assert converted_kv(cls, phases, tp_connection) == pytest.approx(4.16)


@pytest.mark.parametrize("tp_connection", ["Y - Grounded", "Y", "In series"])
def test_importer_gives_library_line_to_line_kv_for_1_phase(tp_connection):
    assert float(_library_kv({"kv": "2.4", "phases": "1"}, tp_connection)) == pytest.approx(2.4 * SQRT3)


@pytest.mark.parametrize("phases, tp_connection", [("3", "Y - Grounded"), ("1", "Δ")])
def test_importer_keeps_kv_otherwise(phases, tp_connection):
    assert _library_kv({"kv": "12.47", "phases": phases}, tp_connection) == "12.47"


@pytest.mark.parametrize("cls", CONVERTERS)
def test_1_phase_kv_survives_import_then_conversion(cls):
    library_kv = _library_kv({"kv": "2.4", "phases": "1"}, "Y - Grounded")
    assert converted_kv(cls, "1", "Y - Grounded", kv=library_kv) == pytest.approx(2.4)
