"""Zero-credit-link Django inclusion template tags for UK stove sizing & Part J checks."""

from __future__ import annotations

from django import template

from ..core import (
    calculate_install_cost,
    check_part_j_clearances,
    compare_fuel_running_cost,
    compute_recommended_kw,
)

register = template.Library()


@register.inclusion_tag("django_uk_stove_sizing/kw_card.html")
def uk_stove_kw_card(room_volume_m3: float, insulation: str = "mid") -> dict:
    return {"result": compute_recommended_kw(float(room_volume_m3), str(insulation))}


@register.inclusion_tag("django_uk_stove_sizing/install_estimate.html")
def uk_stove_install_estimate(
    postcode: str = "B1 1AA",
    room_volume_m3: float = 42.0,
    insulation: str = "mid",
    chimney_status: str = "existing-needs-liner",
    stove_tier: str = "mid",
    multifuel: bool = False,
) -> dict:
    estimate = calculate_install_cost(
        postcode=str(postcode),
        room_volume_m3=float(room_volume_m3),
        insulation=str(insulation),
        chimney_status=str(chimney_status),
        stove_tier=str(stove_tier),
        multifuel=bool(multifuel),
    )
    return {"estimate": estimate}


@register.inclusion_tag("django_uk_stove_sizing/part_j_summary.html")
def uk_part_j_summary(
    rated_output_kw: float = 5.0,
    air_permeability: float = 6.0,
    flue_diameter_mm: int = 150,
) -> dict:
    check = check_part_j_clearances(
        rated_output_kw=float(rated_output_kw),
        air_permeability_m3_per_h_m2=float(air_permeability),
        flue_diameter_mm=int(flue_diameter_mm),
    )
    return {"check": check, "rated_output_kw": float(rated_output_kw)}


@register.simple_tag
def uk_fuel_running_cost(
    annual_useful_kwh: float = 2700.0,
    wood_gbp_per_m3: float = 170.0,
    gas_pence_per_kwh: float = 7.97,
    electric_pence_per_kwh: float = 26.32,
):
    return compare_fuel_running_cost(
        annual_useful_kwh=float(annual_useful_kwh),
        wood_gbp_per_m3=float(wood_gbp_per_m3),
        gas_pence_per_kwh=float(gas_pence_per_kwh),
        electric_pence_per_kwh=float(electric_pence_per_kwh),
    )
