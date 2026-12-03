"""Engine-level checks for conventions the scripts rely on. Skipped if opendssdirect is absent.

Regression for the stability-analysis crash:
    DSSException: Invalid terminal index (0) provided for "Line.sw1". Element has 2 terminals.
`CktElement.Open/Close(Terminal, Phase)` take 1-based terminals; Phase 0 means all phases.
"""
import pytest

dss = pytest.importorskip("opendssdirect")

CIRCUIT = [
    "clear",
    "new circuit.t basekv=12.47 pu=1.0 phases=3 bus1=src",
    "new line.sw1 bus1=src bus2=load switch=yes",
    "new load.l1 bus1=load kv=12.47 kW=100 pf=1 phases=3 model=1",
    "set voltagebases=[12.47]",
    "calcv",
    "solve mode=snap",
]


@pytest.fixture
def circuit():
    for line in CIRCUIT:
        dss.Text.Command(line)
    dss.Circuit.SetActiveElement("Line.sw1")
    yield
    dss.Text.Command("clear")


def test_open_and_close_with_one_based_terminals(circuit):
    for terminal in (1, 2):
        dss.CktElement.Open(terminal, 0)
    assert dss.CktElement.IsOpen(1, 0) and dss.CktElement.IsOpen(2, 0)

    for terminal in (1, 2):
        dss.CktElement.Close(terminal, 0)
    assert not dss.CktElement.IsOpen(1, 0) and not dss.CktElement.IsOpen(2, 0)


def test_terminal_zero_is_rejected(circuit):
    with pytest.raises(Exception) as excinfo:
        dss.CktElement.Open(0, 0)
    assert "terminal" in str(excinfo.value).lower()


def test_text_command_then_result_returns_the_last_command_output(circuit):
    dss.Text.Command("Summary")
    assert "Frequency" in dss.Text.Result()
