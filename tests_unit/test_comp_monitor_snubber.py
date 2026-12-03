"""comp_monitor: warn about very large meter snubber resistance at pre-compile (FakeMdl)."""
import pytest

from dss_thcc_lib.component_scripts import comp_monitor


def warnings_for(mdl, snubber):
    _, mask = mdl.new_subsystem("Monitor1")
    mdl.seed(mask, snubber_val=snubber)
    comp_monitor.warn_large_snubber(mdl, mask)
    return mdl.messages_text("warning")


@pytest.mark.parametrize("snubber", [1e7, "1e7", 2e6])
def test_large_snubber_warns(mdl, snubber):
    # IEEE 13 used 1e7 on every Monitor and Load 634 read ~34% low on HIL.
    (message,) = warnings_for(mdl, snubber)
    assert "Monitor1" in message and "snubber resistance" in message


@pytest.mark.parametrize("snubber", [1e5, 1e4, 1e6, "1e5"])
def test_default_and_moderate_snubber_do_not_warn(mdl, snubber):
    assert warnings_for(mdl, snubber) == []


def test_unparsable_snubber_is_ignored(mdl):
    assert warnings_for(mdl, "snub_var") == []


def test_pre_compilation_warns_even_without_simdss(mdl):
    # pre_compilation returns early with an error when no SimDSS defines the frequency;
    # the snubber check runs before that.
    _, mask = mdl.new_subsystem("Monitor1")
    mdl.seed(mask, snubber_val=1e7)
    comp_monitor.pre_compilation(mdl, mask)
    assert mdl.messages_text("warning") and mdl.messages_text("error")
