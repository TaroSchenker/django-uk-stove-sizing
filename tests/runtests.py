"""Standalone Django test runner for django-uk-stove-sizing."""

import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
sys.path.insert(0, ROOT)

import django
from django.conf import settings
from django.test.utils import get_runner

if not settings.configured:
    settings.configure(
        DEBUG=True,
        SECRET_KEY="test-only-uk-stove-sizing-key",
        INSTALLED_APPS=[
            "django.contrib.contenttypes",
            "django_uk_stove_sizing",
        ],
        TEMPLATES=[
            {
                "BACKEND": "django.template.backends.django.DjangoTemplates",
                "APP_DIRS": True,
                "OPTIONS": {"context_processors": []},
            }
        ],
        DATABASES={"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}},
        USE_TZ=True,
    )

django.setup()
TestRunner = get_runner(settings)
runner = TestRunner(verbosity=2)
failures = runner.run_tests(["tests.test_django_app"])
if failures:
    sys.exit(1)
sys.exit(0)
