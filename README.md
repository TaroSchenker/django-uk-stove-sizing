# django-uk-stove-sizing

Reusable Django 4.2+ / 5.x app providing UK wood-burning stove kW sizing, regional GBP installation cost bands across 120 postcode areas, England Approved Document J hearth/clearance checks, field validators, `UkStoveSizingForm`, and zero-credit-link template tags.

Maintained by [LogBurnerCost](https://logburnercost.co.uk/) (Known by One, LLC).

## Installation

Add `"django_uk_stove_sizing"` to `INSTALLED_APPS` (no database migrations required):

```python
INSTALLED_APPS = [
    ...,
    "django_uk_stove_sizing",
]
```

## Template Tags (Zero External Assets, Zero Credit Links)

```django
{% load uk_stove_sizing_tags %}
{% uk_stove_kw_card 70 'mid' %}
{% uk_stove_install_estimate postcode='SW1A 1AA' room_volume_m3=70 %}
{% uk_part_j_summary rated_output_kw=5.0 air_permeability=4.5 %}
```

## Disclaimer & UK OGL v3.0 Attribution

- Illustrative UK planning estimate only — not HETAS certification, Building Control sign-off, or a binding installer quote.
- Contains public sector information from UK Building Regulations Approved Document J (England, 2010 with 2013 and 2022 amendments), licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

## Links

- [LogBurnerCost UK Calculator](https://logburnercost.co.uk/)
- [UK Stove Sizing Guide](https://logburnercost.co.uk/what-size-log-burner-do-i-need)
- [Approved Document J Reference](https://logburnercost.co.uk/installers/building-regulations-part-j)
