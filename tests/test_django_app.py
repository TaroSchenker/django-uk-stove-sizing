"""Django test suite for django_uk_stove_sizing."""

from django.core.exceptions import ValidationError
from django.template import Context, Template
from django.test import SimpleTestCase

from django_uk_stove_sizing.forms import UkStoveSizingForm
from django_uk_stove_sizing.validators import (
    validate_stove_kw_output,
    validate_uk_chimney_status,
    validate_uk_insulation_band,
    validate_uk_postcode_area,
    validate_uk_stove_tier,
)


class DjangoUkStoveSizingTests(SimpleTestCase):
    def test_validators_accept_valid_inputs(self):
        validate_uk_insulation_band("mid")
        validate_uk_chimney_status("existing-needs-liner")
        validate_uk_stove_tier("mid")
        validate_stove_kw_output(5.0)
        validate_uk_postcode_area("SW1A 1AA")

    def test_validators_reject_invalid_inputs(self):
        with self.assertRaises(ValidationError):
            validate_uk_insulation_band("invalid")
        with self.assertRaises(ValidationError):
            validate_stove_kw_output(0)
        with self.assertRaises(ValidationError):
            validate_uk_postcode_area("ZZ99 1AA")

    def test_form_calculate_matches_v12_parity(self):
        form = UkStoveSizingForm(
            data={
                "postcode": "SW1A 1AA",
                "room_volume_m3": 70.0,
                "insulation": "mid",
                "chimney_status": "existing-needs-liner",
                "stove_tier": "mid",
                "multifuel": True,
            }
        )
        self.assertTrue(form.is_valid(), form.errors)
        est = form.calculate()
        self.assertEqual(est.region_label, "London (inner)")
        self.assertEqual(est.total_low_gbp, 3995)
        self.assertEqual(est.total_mid_gbp, 5570)
        self.assertEqual(est.total_high_gbp, 8175)

    def test_template_tags_render_clean_zero_link_html(self):
        tpl = Template(
            "{% load uk_stove_sizing_tags %}"
            "{% uk_stove_kw_card 70 'mid' %}"
            "{% uk_stove_install_estimate postcode='B1 1AA' room_volume_m3=42 %}"
            "{% uk_part_j_summary rated_output_kw=5.0 air_permeability=4.5 %}"
            "{% uk_fuel_running_cost 2700 170 7.97 26.32 as fuel %}"
            "<p>{{ fuel.wood_pence_per_useful_kwh }}p vs {{ fuel.gas_pence_per_useful_kwh }}p</p>"
        )
        rendered = tpl.render(Context({}))
        self.assertIn("5.00 kW", rendered)
        self.assertIn("3475", rendered)
        self.assertIn("2750 mm", rendered)
        self.assertIn("17.28p vs 8.86p", rendered)
        self.assertIn("Open Government Licence v3.0", rendered)
        self.assertIn("not HETAS certification", rendered)
        # Strict zero-credit-link / zero-external-URL guarantee
        self.assertNotIn("<a ", rendered.lower())
        self.assertNotIn("<a>", rendered.lower())
        self.assertNotIn("http://", rendered.lower())
        self.assertNotIn("https://", rendered.lower())
