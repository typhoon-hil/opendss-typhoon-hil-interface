# Model Partitioning Assistant (stability analysis) with OpenDSS components inside a subsystem.
#
# nested_subsystem.tse: Vsource -> Bus1 -> Line1 -> Bus2 -> [Zone: Coupling1 -> BusZ -> SW1] -> Bus3 -> Line2
# -> Bus4 -> Load1. The coupling and the controlled switch are reachable only through the
# subsystem, which used to hide them (get_all_dss_elements recursion) and, once found, made
# the compensation stage look them up under the wrong OpenDSS names.
import json
from pathlib import Path

import pytest
from typhoon.api.schematic_editor import model as mdl

MODEL = Path(__file__).parent.joinpath("nested_subsystem.tse")

# Runs inside Control Center, where component handlers run. It makes sure the dss_thcc_lib
# package is the one the model's SimDSS component comes from (an older copy installed in
# site-packages can shadow it), then runs what the "Model Partitioning Assistant" button runs.
RUNNER_CODE = '''
import importlib, importlib.util, json, pathlib, sys, traceback
result = {"messages": []}
try:
    simdss = mdl.get_item("SimDSS")
    lib_dir = pathlib.Path(mdl.get_library_resource_dir_path(simdss)).resolve()
    loaded = sys.modules.get("dss_thcc_lib")
    if loaded is None or pathlib.Path(list(loaded.__path__)[0]).resolve() != lib_dir:
        for k in [k for k in sys.modules if k == "dss_thcc_lib" or k.startswith("dss_thcc_lib.")]:
            del sys.modules[k]
        importlib.invalidate_caches()
        spec = importlib.util.spec_from_file_location(
            "dss_thcc_lib", str(lib_dir / "__init__.py"), submodule_search_locations=[str(lib_dir)])
        module = importlib.util.module_from_spec(spec)
        sys.modules["dss_thcc_lib"] = module
        spec.loader.exec_module(module)
    import dss_thcc_lib.component_scripts.comp_simdss as cs
    result["script"] = cs.__file__
    result["couplings"] = [mdl.get_fqn(c) for c in cs.get_all_dss_elements(mdl, ["Coupling"])]
    result["switches"] = [mdl.get_fqn(c) for c in cs.get_all_dss_elements(mdl, ["Controlled Switch"])]

    class _Recorder:
        def __init__(self, real):
            self._real = real
        def __getattr__(self, name):
            return getattr(self._real, name)
        def info(self, msg, *args, **kwargs):
            result["messages"].append(str(msg))
            return self._real.info(msg, *args, **kwargs)

    cs.run_stability_analysis(_Recorder(mdl), mdl.get_mask(simdss))
    result["status"] = "ok"
except Exception:
    result["status"] = "exception"
    result["traceback"] = traceback.format_exc()
pathlib.Path(RESULT_PATH).write_text(json.dumps(result), encoding="utf-8")
'''


@pytest.fixture(scope="module")
def stability_result(tmp_path_factory):
    result_path = tmp_path_factory.mktemp("nested_subsystem").joinpath("result.json")
    mdl.load(str(MODEL))
    try:
        runner = mdl.create_component("core/Empty Subsystem", name="zz_test_runner", position=(7400, 7400))
        mask = mdl.create_mask(runner)
        run_prop = mdl.create_property(mask, name="run", widget="edit")
        mdl.set_handler_code(run_prop, "property_value_changed",
                             f"RESULT_PATH = {str(result_path)!r}\n" + RUNNER_CODE)
        mdl.set_property_value(run_prop, "1")
    finally:
        mdl.close_model()  # in-memory changes (runner, analysis settings) are discarded
    return json.loads(result_path.read_text(encoding="utf-8"))


def test_runs_the_library_of_the_model(stability_result):
    lib_dir = Path(__file__).parents[3].joinpath("dss_thcc_lib")
    assert Path(stability_result["script"]).resolve().is_relative_to(lib_dir.resolve())


def test_finds_coupling_and_switch_inside_subsystem(stability_result):
    assert stability_result["couplings"] == ["Zone.Coupling1"]
    assert stability_result["switches"] == ["Zone.SW1"]


def test_stability_analysis_completes(stability_result):
    assert stability_result["status"] == "ok", stability_result.get("traceback")
    assert "Stability analysis Completed." in stability_result["messages"]
    assert any("Coupling1 Element" in m for m in stability_result["messages"])
