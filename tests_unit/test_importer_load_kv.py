"""Importer: Load kV convention between OpenDSS and the library.

The library's Vn_3ph is line-to-line for any phase count (a grounded 1-phase load uses
Vn_3ph / sqrt(3) on HIL), and tse_to_opendss divides it by sqrt(3) for 1-phase grounded
wye loads. OpenDSS gives a 1-phase wye load's kV line-to-neutral, so the importer has to
multiply it back.
"""
import pytest

dss = pytest.importorskip("opendssdirect")
from importer.importer_files.components import mask_prop_conversion as mpc  # noqa: E402

SQRT3 = 3 ** 0.5


@pytest.fixture(scope="module")
def circuit():
    dss.Text.Command("clear")
    dss.Text.Command("new circuit.t basekv=12.47 pu=1 phases=3 bus1=src")
    dss.Text.Command("new Load.y1 phases=1 bus1=src.1 kV=7.2 kW=100 kvar=30 model=2")
    dss.Text.Command("new Load.d1 phases=1 bus1=src.1.2 kV=12.47 kW=100 kvar=30 conn=delta model=2")
    dss.Text.Command("new Load.y3 phases=3 bus1=src kV=12.47 kW=300 kvar=90 model=2")
    yield
    dss.Text.Command("clear")


def test_1_phase_grounded_wye_load_gets_line_to_line_kv(circuit):
    # Regression: copied 7.2 kV as is, so the round trip ran the load at 7.2 / sqrt(3).
    props = mpc.load("y1")
    assert props["tp_connection"] == "Y - Grounded"
    assert float(props["Vn_3ph"]) == pytest.approx(7.2 * SQRT3)


@pytest.mark.parametrize("name", ["d1", "y3"])
def test_other_loads_keep_kv(circuit, name):
    assert float(mpc.load(name)["Vn_3ph"]) == pytest.approx(12.47)
