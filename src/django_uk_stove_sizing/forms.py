"""Django form for deterministic UK stove sizing and installation planning."""

from __future__ import annotations

from django import forms

from .core import calculate_install_cost
from .validators import validate_uk_postcode_area


class UkStoveSizingForm(forms.Form):
    postcode = forms.CharField(
        max_length=12,
        initial="B1 1AA",
        validators=[validate_uk_postcode_area],
        help_text="UK postcode or postcode area for regional labour adjustment.",
    )
    room_volume_m3 = forms.FloatField(
        min_value=5.0,
        max_value=500.0,
        initial=42.0,
        help_text="Room volume in cubic metres (length × width × height).",
    )
    insulation = forms.ChoiceField(
        choices=[
            ("pre1919", "Pre-1919 (poor insulation — divisor 10)"),
            ("mid", "1919–2006 (average — divisor 14)"),
            ("post2006", "Post-2006 (very good — divisor 20)"),
        ],
        initial="mid",
    )
    chimney_status = forms.ChoiceField(
        choices=[
            ("existing-lined", "Existing chimney, already lined"),
            ("existing-needs-liner", "Existing chimney, needs a new liner"),
            ("no-chimney", "No chimney — twin-wall flue needed"),
        ],
        initial="existing-needs-liner",
    )
    stove_tier = forms.ChoiceField(
        choices=[
            ("entry", "Entry-level (£500–£1,500)"),
            ("mid", "Mid-range (£1,500–£3,000)"),
            ("premium", "Premium (£3,000–£8,000)"),
        ],
        initial="mid",
    )
    multifuel = forms.BooleanField(required=False, initial=False)

    def calculate(self):
        if not self.is_valid():
            raise ValueError("Form must be valid before calling calculate().")
        cd = self.cleaned_data
        return calculate_install_cost(
            postcode=cd["postcode"],
            insulation=cd["insulation"],
            room_volume_m3=cd["room_volume_m3"],
            chimney_status=cd["chimney_status"],
            stove_tier=cd["stove_tier"],
            multifuel=cd["multifuel"],
        )
