"""opendss_lib.tlib, "single-phase CPL": the snubber capacitor stays out of the reference.

On HIL the snubber capacitor C1 draws (almost) no current, but the current reference
subtracted its nominal current through Gain40 (-wC), which turned into an extra inductive
current: constant-power and ZIP loads read Q ~16% high in tests/performance/test_load.
C1 is now negligible and Gain40 is zero, so the pair is out consistently.
"""
import re
from pathlib import Path

TLIB = Path(__file__).parents[1] / "dss_thcc_lib" / "opendss_lib.tlib"


def single_phase_cpl_block():
    text = TLIB.read_text(encoding="utf-8")
    start = text.index('component Subsystem "single-phase CPL" {')
    end = text.index("\n            component Subsystem ", start + 1)
    return text[start:end]


def component_body(block, kind, name):
    match = re.search(rf'component "{re.escape(kind)}" {name} \{{(.*?)\n {{16}}\}}', block, re.S)
    assert match, f"{kind} {name} not found in single-phase CPL"
    return match.group(1)


def test_snubber_capacitor_is_negligible():
    assert 'capacitance = "1e-12"' in component_body(single_phase_cpl_block(), "core/Capacitor", "C1")


def test_reference_does_not_subtract_capacitor_current():
    assert 'gain = "0"' in component_body(single_phase_cpl_block(), "core/Gain", "Gain40")
