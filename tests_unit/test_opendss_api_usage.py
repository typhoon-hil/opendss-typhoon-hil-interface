"""Static checks on how the project calls the OpenDSSDirect API.

Both historical incidents in this codebase were calls that cannot work with the
pinned library and were only found by running Typhoon:
  * `dss.Command(...)`  -> no such attribute on `opendssdirect`
  * `dss.run_command()` / `dss.utils.run_command()` -> deprecated upstream

These tests parse every project source file (no imports, no engine needed) and
look at attribute chains rooted at the OpenDSS module alias.
"""
import ast
import pathlib

import pytest

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
SCAN_DIRS = ("dss_thcc_lib", "importer", "tests", "tse_to_opendss")
SKIP_PARTS = {"venv", "__pycache__", "build", "dist", "typhoon_package", "site-packages", ".git"}
# Names under which the opendssdirect module appears in this codebase.
DSS_ROOTS = ("self.dss", "dss", "opendssdirect", "odd")


def project_sources():
    for top in SCAN_DIRS:
        base = REPO_ROOT / top
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*.py")):
            if SKIP_PARTS.isdisjoint(path.relative_to(REPO_ROOT).parts):
                yield path


def dotted(node):
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        head = dotted(node.value)
        return f"{head}.{node.attr}" if head else None
    return None


def chains_in_source(source, filename="<memory>"):
    """Yield (lineno, [attr, ...]) for every attribute chain rooted at the OpenDSS alias,
    e.g. `dss.Text.Command` -> (n, ["Text", "Command"])."""
    seen = set()
    for node in ast.walk(ast.parse(source, filename=filename)):
        if not isinstance(node, ast.Attribute):
            continue
        full = dotted(node)
        for root in DSS_ROOTS:
            if full and full.startswith(root + "."):
                key = (node.lineno, full)
                if key not in seen:
                    seen.add(key)
                    yield node.lineno, full[len(root) + 1:].split(".")
                break


def dss_chains(path):
    return chains_in_source(path.read_text(encoding="utf-8", errors="replace"), str(path))


def test_sources_were_found():
    assert any(True for _ in project_sources()), "no project sources found; SCAN_DIRS is wrong"


def test_no_deprecated_run_command_calls():
    offenders = [
        f"{path.relative_to(REPO_ROOT)}:{lineno}  ({'.'.join(chain)})"
        for path in project_sources()
        for lineno, chain in dss_chains(path)
        if chain[-1] == "run_command"
    ]
    assert not offenders, (
        "Deprecated OpenDSSDirect run_command found; use dss.Text.Command(cmd) and, if the "
        "output is needed, dss.Text.Result():\n  " + "\n  ".join(offenders)
    )


def test_attribute_chains_exist_in_installed_opendssdirect():
    odd = pytest.importorskip("opendssdirect")
    problems = []
    for path in project_sources():
        for lineno, chain in dss_chains(path):
            where = f"{path.relative_to(REPO_ROOT)}:{lineno}  dss.{'.'.join(chain)}"
            if not hasattr(odd, chain[0]):
                problems.append(where + f"   ('{chain[0]}' is not an opendssdirect attribute)")
                continue
            if len(chain) > 1:
                try:
                    holder = getattr(odd, chain[0])
                except Exception:
                    continue  # attribute needs an active circuit to evaluate; skip
                if not hasattr(holder, chain[1]):
                    problems.append(where + f"   ('{chain[1]}' missing on dss.{chain[0]})")
    assert not problems, "Calls that do not exist in the installed opendssdirect:\n  " + "\n  ".join(problems)


# ----------------------------------------------------------- the checker itself
@pytest.mark.parametrize("source, expected_last", [
    ("dss.run_command('x')", "run_command"),
    ("dss.utils.run_command('x')", "run_command"),
    ("self.dss.utils.run_command('x')", "run_command"),
    ("dss.Command('x')", "Command"),
])
def test_checker_recognises_the_known_bad_patterns(source, expected_last):
    chains = [chain for _, chain in chains_in_source(source)]
    assert any(chain[-1] == expected_last for chain in chains)


def test_checker_ignores_local_functions_named_run_command():
    source = "run_command(self.mdl_ref, 'x')\nobj.run_command('y')"
    assert list(chains_in_source(source)) == []
