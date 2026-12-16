"""Django field validators for UK stove sizing & installation planning inputs."""

from __future__ import annotations

import re
from django.core.exceptions import ValidationError

from .core import CHIMNEY_COSTS, INSULATION_COEFFICIENTS, REGIONAL_MULTIPLIERS, STOVE_TIERS


def validate_uk_insulation_band(value: str) -> None:
    if value not in INSULATION_COEFFICIENTS:
        raise ValidationError(
            "Invalid UK insulation band '%(value)s'. Choose one of: pre1919, mid, post2006.",
            code="invalid_insulation_band",
            params={"value": value},
        )


def validate_uk_chimney_status(value: str) -> None:
    if value not in CHIMNEY_COSTS:
        raise ValidationError(
            "Invalid chimney status '%(value)s'.",
            code="invalid_chimney_status",
            params={"value": value},
        )


def validate_uk_stove_tier(value: str) -> None:
    if value not in STOVE_TIERS:
        raise ValidationError(
            "Invalid stove tier '%(value)s'. Choose entry, mid, or premium.",
            code="invalid_stove_tier",
            params={"value": value},
        )


def validate_stove_kw_output(value: float) -> None:
    try:
        num = float(value)
    except (TypeError, ValueError) as exc:
        raise ValidationError("Rated stove output must be a number in kW.", code="invalid_kw") from exc
    if num <= 0 or num > 50:
        raise ValidationError(
            "Rated stove output must be between 0.1 kW and 50 kW.",
            code="kw_out_of_range",
        )


def validate_uk_postcode_area(value: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ValidationError("Enter a UK postcode or postcode area (e.g. SW1A 1AA or B1).", code="empty_postcode")
    cleaned = re.sub(r"\s+", "", value.upper())
    match = re.match(r"^[A-Z]{1,2}", cleaned)
    if not match:
        raise ValidationError("Postcode must start with a UK postcode area letter prefix.", code="invalid_postcode")
    prefix = match.group(0)
    if prefix not in REGIONAL_MULTIPLIERS and prefix[:1] not in REGIONAL_MULTIPLIERS:
        raise ValidationError(
            "Unrecognised UK postcode area '%(prefix)s'.",
            code="unknown_postcode_area",
            params={"prefix": prefix},
        )
