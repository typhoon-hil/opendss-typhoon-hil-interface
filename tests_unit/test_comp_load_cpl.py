"""comp_load.load_pre_compile_function: constant-power (CPL) setpoints (FakeMdl)."""
import pytest

from dss_thcc_lib.component_scripts import comp_load

BASE = {"fn": 60, "Sn_3ph": 10.0, "pf_3ph": 0.92, "conn_type": "Y - Grounded", "phases": "3",
        "Vn_3ph": 4.16, "S_Ts": [1.0], "load_model": "Constant Power", "loadshape": [1.0],
        "loadshape_int": 1, "T_mode": "Loadshape index", "T_Ts": [0], "v_min_max": [0.95, 1.05]}


def run(mdl, **overrides):
    _, mask = mdl.new_subsystem("Load1")
    comp_load.load_pre_compile_function(mdl, mask, {**BASE, **overrides})
    return {k: mdl.get_property_value(mdl.prop(mask, k)) for k in ("P_CPL", "Q_CPL", "pf")}


@pytest.mark.parametrize("mode, q_sign", [("Lag", 1), ("Lead", -1)])
def test_cpl_consumes_active_power_for_either_power_factor_sign(mdl, mode, q_sign):
    # Regression: the "Lead" branch used the negative OpenDSS pf for P as well, so a
    # leading constant-power load generated active power on HIL.
    vals = run(mdl, pf_mode_3ph=mode)
    assert vals["P_CPL"] == pytest.approx(10.0 * 0.92)
    assert vals["Q_CPL"] == pytest.approx(q_sign * 10.0 * (1 - 0.92 ** 2) ** 0.5)
    assert vals["pf"] == pytest.approx(q_sign * 0.92)  # OpenDSS sign convention


def test_cpl_unity_power_factor(mdl):
    vals = run(mdl, pf_mode_3ph="Unit")
    assert (vals["P_CPL"], vals["Q_CPL"], vals["pf"]) == (10.0, 0, 1.0)
