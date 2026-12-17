"""Learning-rate tuning amendment: grid, endpoints, selection rule and seed intervals.

See reports/amendment-tuning.md for the registered rules these tests pin down.
"""
import math

import pytest
import torch

from hyperhyperllm.analysis import extend, family, needed, select, seed_t, T975
from hyperhyperllm.study import RUNS, ORDER, TUNING, EXTENSION, groups, registered


def test_tuning_runs_stay_outside_the_registered_queue():
    """The registered order, counts and stopping rules are untouched by the amendment."""
    assert len(TUNING) == len(set(TUNING)) == 65
    assert not set(TUNING) & set(ORDER)
    assert all(not registered(RUNS[i]) for i in TUNING)
    assert TUNING[:2] == ["82", "146"] and RUNS["82"]["check"] == "14" and RUNS["146"]["check"] == "02"


def test_tuning_endpoints_and_dense_routing():
    """Tuning cells score only the primary endpoint plus the generator-input swap."""
    assert groups(RUNS["82"]) == ["E09.0", "E11.0"]
    assert groups(RUNS["83"]) == ["E09.0"]
    assert groups(RUNS["84"]) == groups(RUNS["85"]) == groups(RUNS["146"]) == ["E02.0"]
    assert groups(RUNS["130"]) == groups(RUNS["131"]) == ["E03.0"]
    assert groups(RUNS["138"]) == ["E21.0", "E23.0"] and groups(RUNS["139"]) == ["E22.0"]
    # Dense routing now keys on the generator, not on the run number: registered runs unchanged.
    assert groups(RUNS["68"]) == ["E21.0", "E23.0", "E24.0"] and groups(RUNS["69"]) == ["E22.0", "E24.0"]
    assert groups(RUNS["72"]) == ["E21.0", "E23.0"] and groups(RUNS["73"]) == ["E22.0"]


def test_grid_is_complete_and_balanced():
    """Every arm and seed has the same five peak rates, so the search effort is equal."""
    cells = {}
    for rid, r in RUNS.items():
        key = family(r)
        if key and "extension" not in r:
            cells.setdefault(key + (r["seed"],), []).append(r["lr"])
    primary = {k: sorted(v) for k, v in cells.items() if k[0] == "primary"}
    assert len(primary) == 12
    assert all(v == [.001, .002, .004, .008, .016] for v in primary.values())
    assert sorted(cells[("static", "two", 0)]) == sorted(cells[("static", "one", 0)]) == [.001, .002, .004, .008, .016]
    assert sorted(cells[("dense", "two", 0)]) == [.00025, .0005, .001, .002, .004]
    assert family(RUNS["13"]) is None and family(RUNS["14"]) is None  # earlier sweep kept separate
    assert family(RUNS["146"]) is None  # repeat check is not a grid cell


def test_only_the_rate_differs_from_the_registered_arm():
    """Same seed, arm and starting weights as the matching registered fit."""
    from hyperhyperllm.networks import make
    def strip(r):
        return {k: v for k, v in r.items() if k not in ("id", "lr", "tuning", "check")}
    for tuned, base in (("84", "02"), ("85", "03"), ("88", "06"), ("89", "07"), ("94", "01"),
                        ("82", "01"), ("83", "04"), ("127", "12"), ("146", "02")):
        a, b = RUNS[tuned], RUNS[base]
        assert strip(a) == strip(b) and a["seed"] == b["seed"]
        sa, sb = make(a, "cpu").state_dict(), make(b, "cpu").state_dict()
        assert sa.keys() == sb.keys() and all(torch.equal(sa[k], sb[k]) for k in sa)


def test_selection_rule():
    """Lowest seed mean; failed fits are +inf; ties within 1e-4 go to the lower rate."""
    assert select({.001: [3., 3.], .002: [2., None]}) is None
    chosen = select({.001: [3., 3.], .002: [2.5, 2.5], .004: [2.50005, 2.50005]})
    assert chosen["lr"] == .002 and not chosen["edge"]
    chosen = select({.001: [3., 3.], .002: [2.9, 2.9], .004: [float("inf"), 1.]})
    assert chosen["lr"] == .002 and chosen["edge"] is False
    chosen = select({.001: [3., 3.], .002: [2.9, 2.9], .004: [2., 2.]})
    assert chosen["lr"] == .004 and chosen["edge"]


def test_seed_interval_by_hand():
    """Three values 1, 2, 3: mean 2, SD 1, half-width t(0.975, 2)/sqrt(3)."""
    out = seed_t([1., 2., 3.])
    assert out["mean"] == 2 and out["sd"] == pytest.approx(1) and out["df"] == 2
    assert out["high"] - 2 == pytest.approx(T975[2] / math.sqrt(3))
    assert T975[2] == pytest.approx(4.303, abs=5e-4)
    t = T975[2]  # the 0.975 quantile of the df=2 t CDF, 1/2 + t / (2 sqrt(2 + t^2))
    assert .5 + t / (2 * math.sqrt(2 + t * t)) == pytest.approx(.975, abs=1e-15)
    assert seed_t([1., 2.]) is None


def test_extension_extends_only_edge_arms_by_doubling():
    """reports/amendment-tuning-extension.md: runs 147-170, two rungs, edge arms only."""
    assert EXTENSION == [str(i) for i in range(147, 171)]
    assert not set(EXTENSION) & (set(ORDER) | set(TUNING))
    arms = {}
    for rid in EXTENSION:
        r = RUNS[rid]
        arms.setdefault((family(r), r["extension"]), set()).add((r["seed"], r["lr"]))
    for arm in (("primary", "one"), ("primary", "direct"), ("primary", "matched")):
        assert arms[(arm, 1)] == {(s, .032) for s in (0, 1, 2)}
        assert arms[(arm, 2)] == {(s, .064) for s in (0, 1, 2)}
    assert arms[(("static", "one"), 1)] == {(0, .032)} and arms[(("static", "one"), 2)] == {(0, .064)}
    for arm in (("dense", "two"), ("dense", "one")):
        assert arms[(arm, 1)] == {(0, .008)} and arms[(arm, 2)] == {(0, .016)}
    assert not any(k[0][1] == "two" and k[0][0] != "dense" for k in arms)  # interior optima


def test_extension_cells_match_their_arm_except_rate():
    """Same profile, seed and starting weights as the arm's top-rate tuning cell."""
    from hyperhyperllm.networks import make
    def strip(r):
        return {k: v for k, v in r.items() if k not in ("id", "lr", "extension")}
    for grown, base in (("147", "119"), ("151", "124"), ("155", "129"), ("156", "137"),
                        ("157", "144"), ("158", "145"), ("165", "127"), ("170", "145")):
        a, b = RUNS[grown], RUNS[base]
        assert strip(a) == strip(b)
        sa, sb = make(a, "cpu").state_dict(), make(b, "cpu").state_dict()
        assert all(torch.equal(sa[k], sb[k]) for k in sa)
    assert groups(RUNS["147"]) == ["E09.0"] and groups(RUNS["148"]) == ["E02.0"]
    assert groups(RUNS["157"]) == ["E21.0", "E23.0"] and groups(RUNS["158"]) == ["E22.0"]


def test_rung_two_rule():
    """Extend only when the arm selects its rung-1 rate; undecided while cells are pending."""
    table = {.008: [2.40, 2.41], .016: [2.37, 2.38], .032: [2.36, 2.36]}
    assert extend(table, .032) is True
    assert extend({**table, .032: [2.39, 2.39]}, .032) is False
    assert extend({**table, .032: [float("inf"), 2.0]}, .032) is False
    assert extend({**table, .032: [2.37495, 2.37495]}, .032) is False  # within 1e-4: tie goes to 0.016
    assert extend({**table, .032: [2.3, None]}, .032) is None
    assert needed("147") is True and needed("82") is None
