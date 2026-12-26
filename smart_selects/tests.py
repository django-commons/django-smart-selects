import unittest
from unittest.mock import patch

from django import forms
from django.test import override_settings

from .db_fields import ChainedForeignKey, GroupedForeignKey


class AssertReconstructibleMixin:
    def assert_reconstructible(self, *field_args, **field_kwargs):
        field_instance = self.field_class(*field_args, **field_kwargs)
        name, path, args, kwargs = field_instance.deconstruct()
        new_instance = self.field_class(*args, **kwargs)

        for attr_name in self.deconstruct_attrs:
            self.assertEqual(
                getattr(field_instance, attr_name), getattr(new_instance, attr_name)
            )


class JqueryMediaTests(unittest.TestCase):
    def setUp(self):
        from smart_selects import widgets

        self.widgets = widgets

        class DummyWidget(widgets.JqueryMediaMixin, forms.Select):
            pass

        self.widget = DummyWidget()

    def _js(self, **attrs):
        with override_settings(DEBUG=True), patch.multiple(self.widgets, **attrs):
            return list(self.widget.media._js)

    def test_default_loads_google_cdn(self):
        self.assertEqual(
            self._js(JQUERY_URL=True, USE_DJANGO_JQUERY=False),
            [self.widgets.DEFAULT_JQUERY_URL],
        )

    def test_true_uses_default_cdn_url_not_bool(self):
        self.assertEqual(
            self._js(JQUERY_URL=True, USE_DJANGO_JQUERY=False),
            ["https://ajax.googleapis.com/ajax/libs/jquery/2.2.0/jquery.min.js"],
        )

    def test_custom_url(self):
        self.assertEqual(
            self._js(
                JQUERY_URL="https://example.com/jquery.js",
                USE_DJANGO_JQUERY=False,
            ),
            ["https://example.com/jquery.js"],
        )

    def test_false_disables_jquery(self):
        self.assertEqual(self._js(JQUERY_URL=False, USE_DJANGO_JQUERY=False), [])

    def test_use_django_jquery_with_default_url(self):
        self.assertEqual(
            self._js(JQUERY_URL=True, USE_DJANGO_JQUERY=True),
            ["admin/js/vendor/jquery/jquery.js", "admin/js/jquery.init.js"],
        )

    def test_use_django_jquery_with_none_url(self):
        self.assertEqual(
            self._js(JQUERY_URL=None, USE_DJANGO_JQUERY=True),
            ["admin/js/vendor/jquery/jquery.js", "admin/js/jquery.init.js"],
        )

    def test_falsy_url_uses_bundled_jquery(self):
        self.assertEqual(
            self._js(JQUERY_URL=None, USE_DJANGO_JQUERY=False),
            ["vendor/jquery/jquery.js", "jquery.init.js"],
        )


class ChainedForeignKeyTests(AssertReconstructibleMixin, unittest.TestCase):
    def setUp(self):
        self.field_class = ChainedForeignKey
        self.deconstruct_attrs = [
            "chained_field",
            "chained_model_field",
            "show_all",
            "auto_choose",
            "view_name",
        ]

    def test_deconstruct_basic(self):
        self.assert_reconstructible(
            "myapp.MyModel",
            chained_field="a_chained_field",
            chained_model_field="the_chained_model_field",
            show_all=False,
            auto_choose=True,
        )

    def test_deconstruct_mostly_default(self):
        self.assert_reconstructible("myapp.MyModel")

    def test_deconstruct_non_default(self):
        self.assert_reconstructible(
            "myapp.MyModel",
            chained_field="a_chained_field",
            chained_model_field="the_chained_model_field",
            show_all=True,
            auto_choose=True,
        )


class GroupedForeignKeyTests(AssertReconstructibleMixin, unittest.TestCase):
    def setUp(self):
        self.field_class = GroupedForeignKey
        self.deconstruct_attrs = ["group_field"]

    def test_deconstruct_basic(self):
        self.assert_reconstructible("myapp.MyModel", "the_group_field")
