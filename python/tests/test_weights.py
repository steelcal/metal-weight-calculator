import math

import pytest

from steelcal_weights import weights as w


def approx(x, rel=1e-4):
    return pytest.approx(x, rel=rel)


def test_plate_10mm_per_m2():
    assert w.plate_kg_per_m2(10) == approx(78.5)


def test_plate_sheet_1220x2440x1_5():
    # 1.22 * 2.44 * 1.5 * 7.85 = 35.051 kg
    assert w.plate_kg(2440, 1220, 1.5) == approx(35.0514, rel=1e-4)


def test_round_bar_matches_d2_over_162():
    # Common site rule: kg/m = d^2 / 162.28
    for d in (8, 12, 16, 25, 32):
        assert w.round_bar(d) == approx(d * d / 162.2, rel=2e-3)


def test_round_pipe_classic_constant():
    # (OD - t) * t * 0.02466 kg/m for steel 7850
    assert w.round_pipe(60.3, 3.6) == approx((60.3 - 3.6) * 3.6 * 0.02466, rel=1e-3)


def test_square_tube_40x40x2():
    # 40^2 - 36^2 = 304 mm2 -> 2.3864 kg/m
    assert w.square_tube(40, 2) == approx(2.3864)


def test_rect_tube_100x50x3():
    # 5000 - 94*44 = 864 mm2 -> 6.7824 kg/m
    assert w.rectangular_tube(100, 50, 3) == approx(6.7824)


def test_flat_bar_50x6():
    assert w.flat_bar(50, 6) == approx(2.355)


def test_angle_50x50x5():
    # 5 * 95 = 475 mm2 -> 3.72875 kg/m (sharp corners)
    assert w.angle(50, 50, 5) == approx(3.72875)


def test_hex_bar():
    assert w.hex_bar(20) == approx(math.sqrt(3) / 2 * 400 * 7850e-6)


def test_square_bar():
    assert w.square_bar(20) == approx(3.14)


def test_stainless_heavier_than_carbon():
    assert w.flat_bar(50, 6, "stainless_304") > w.flat_bar(50, 6)


def test_aluminium_density():
    assert w.flat_bar(50, 6, "aluminium") == approx(0.81)


@pytest.mark.parametrize("fn,args", [
    (w.round_pipe, (10, 5)),
    (w.square_tube, (20, 10)),
    (w.angle, (40, 40, 40)),
    (w.flat_bar, (0, 5)),
    (w.round_bar, (-1,)),
])
def test_invalid_dimensions_rejected(fn, args):
    with pytest.raises(ValueError):
        fn(*args)


def test_unknown_material_rejected():
    with pytest.raises(ValueError):
        w.flat_bar(10, 10, "unobtanium")


def test_conversions():
    assert w.kg_to_lb(1) == approx(2.20462)
    assert w.inch_to_mm(1) == 25.4
    assert w.kg_per_m_to_lb_per_ft(1.48816) == approx(1.0, rel=1e-4)
