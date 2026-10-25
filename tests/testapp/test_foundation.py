from pathlib import Path

from django import forms
from django.contrib.auth.models import User
from django.template import Context, Template
from django.template.loader import get_template
from django.test import TestCase

import towel_foundation
from towel_foundation.templatetags.mark_current import mark_current
from towel_foundation.widgets import APIAutocompletionWidget


TEMPLATES_DIR = Path(towel_foundation.__file__).parent / "templates"


class FoundationTest(TestCase):
    def test_templates_compile(self):
        names = sorted(
            str(path.relative_to(TEMPLATES_DIR))
            for path in TEMPLATES_DIR.rglob("*.html")
        )
        self.assertTrue(names)
        for name in names:
            with self.subTest(name=name):
                get_template(name)

    def test_login(self):
        response = self.client.get("/accounts/login/")
        self.assertContains(response, 'name="username"')
        self.assertTemplateUsed(response, "base.html")

    def test_mark_current(self):
        navigation = "\n".join(
            [
                '<li><a href="/">Home</a></li>',
                '<li><a href="/products/">Products</a></li>',
                '<li><a class="nav" href="/products/">Products</a></li>',
            ]
        )
        self.assertEqual(
            mark_current(navigation, "/products/shoes/"),
            "\n".join(
                [
                    '<li><a href="/">Home</a></li>',
                    '<li class="active"><a class="active" href="/products/">Products</a></li>',
                    '<li><a class="nav active" href="/products/">Products</a></li>',
                ]
            ),
        )

    def test_mark_current_tag(self):
        template = Template(
            "{% load mark_current %}"
            "{% mark_current path %}"
            '<li><a href="/about/">About</a></li>'
            "{% endmark_current %}"
        )
        self.assertEqual(
            template.render(Context({"path": "/about/"})),
            '<li class="active"><a class="active" href="/about/">About</a></li>',
        )

    def test_date_format(self):
        template = Template("{% load foundation_tags %}{% date_format %}")
        self.assertEqual(template.render(Context()), "yyyy-mm-dd")

    def test_autocompletion_widget(self):
        user = User.objects.create(username="test")

        class Form(forms.Form):
            user = forms.ModelChoiceField(
                queryset=User.objects.all(),
                widget=APIAutocompletionWidget(url="/api/users/"),
            )

        html = str(Form(initial={"user": user.pk})["user"])
        self.assertIn('type="hidden"', html)
        self.assertIn('id="id_user_typeahead" value="test"', html)
        self.assertIn("/api/users/", html)
