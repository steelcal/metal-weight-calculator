"""Deterministic steel weight formulas.

All dimensions in millimetres, density in kg/m^3, results in kg per metre.
Hollow and angle sections use sharp-corner geometry (no corner radius); real
mill weights can differ by a few percent and by rolling tolerance.

Changing any formula or density requires a PR, passing tests and owner approval.
"""
from __future__ import annotations

import math

DENSITY_KG_M3 = {
    "carbon_steel": 7850.0,
    "mild_steel": 7850.0,
    "galvanized_steel": 7850.0,  # zinc coating mass not included
    "stainless_304": 7930.0,
    "stainless_316": 7980.0,
    "aluminium": 2700.0,
}

_MM2_TO_M2 = 1e-6


def _density(material: str) -> float:
    try:
        return DENSITY_KG_M3[material]
    except KeyError as exc:
        raise ValueError(f"Unknown material '{material}'") from exc


def _positive(**dims: float) -> None:
    for name, value in dims.items():
        if value is None or value <= 0:
            raise ValueError(f"{name} must be > 0")


def _kg_per_m(area_mm2: float, material: str) -> float:
    return area_mm2 * _MM2_TO_M2 * _density(material)


def plate_kg_per_m2(thickness: float, material: str = "carbon_steel") -> float:
    """Plate / sheet weight per square metre."""
    _positive(thickness=thickness)
    return thickness / 1000.0 * _density(material)


def plate_kg(length: float, width: float, thickness: float, material: str = "carbon_steel") -> float:
    """Weight of one plate or sheet (all dimensions mm)."""
    _positive(length=length, width=width)
    return plate_kg_per_m2(thickness, material) * (length / 1000.0) * (width / 1000.0)


def round_bar(d: float, material: str = "carbon_steel") -> float:
    _positive(d=d)
    return _kg_per_m(math.pi / 4.0 * d * d, material)


def square_bar(a: float, material: str = "carbon_steel") -> float:
    _positive(a=a)
    return _kg_per_m(a * a, material)


def hex_bar(across_flats: float, material: str = "carbon_steel") -> float:
    _positive(across_flats=across_flats)
    return _kg_per_m(math.sqrt(3) / 2.0 * across_flats ** 2, material)


def flat_bar(width: float, thickness: float, material: str = "carbon_steel") -> float:
    _positive(width=width, thickness=thickness)
    return _kg_per_m(width * thickness, material)


def round_pipe(od: float, wall: float, material: str = "carbon_steel") -> float:
    _positive(od=od, wall=wall)
    if 2 * wall >= od:
        raise ValueError("wall too thick for outside diameter")
    return _kg_per_m(math.pi * (od - wall) * wall, material)


def rectangular_tube(height: float, width: float, wall: float, material: str = "carbon_steel") -> float:
    _positive(height=height, width=width, wall=wall)
    if 2 * wall >= min(height, width):
        raise ValueError("wall too thick for section")
    return _kg_per_m(height * width - (height - 2 * wall) * (width - 2 * wall), material)


def square_tube(side: float, wall: float, material: str = "carbon_steel") -> float:
    return rectangular_tube(side, side, wall, material)


def angle(leg_a: float, leg_b: float, thickness: float, material: str = "carbon_steel") -> float:
    _positive(leg_a=leg_a, leg_b=leg_b, thickness=thickness)
    if thickness >= min(leg_a, leg_b):
        raise ValueError("thickness too large for legs")
    return _kg_per_m(thickness * (leg_a + leg_b - thickness), material)


# Unit conversions
KG_PER_LB = 0.45359237
MM_PER_INCH = 25.4
M_PER_FT = 0.3048


def kg_to_lb(kg: float) -> float:
    return kg / KG_PER_LB


def inch_to_mm(inch: float) -> float:
    return inch * MM_PER_INCH


def kg_per_m_to_lb_per_ft(kg_m: float) -> float:
    return kg_to_lb(kg_m) * M_PER_FT
