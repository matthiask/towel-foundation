Change log
==========

Next version
~~~~~~~~~~~~

- Dropped support for Python 3.9.

0.32 (2026-10-25)
~~~~~~~~~~~~~~~~~

- Fixed ``base.html`` (and every template extending it) by loading the
  ``static`` template tag library instead of ``staticfiles``, which was removed
  in Django 3.0.
- Added a test suite, run using pytest through tox.
- Added GitHub Actions. Added Python 3.9 to 3.15 and Django 3.2, 4.2, 5.2, 6.0
  and 6.1 to the CI matrix.
- Started publishing releases to PyPI using trusted publishing.
- Converted the packaging metadata to ``pyproject.toml`` and switched the
  build backend to hatchling.


`0.30.0`_ (2022-05-19)
~~~~~~~~~~~~~~~~~~~~~~

- **BACKWARDS INCOMPATIBLE:** Dropped Python 2 compatibility. Raised the
  minimum versions to Django 3.2 and Towel 0.30.
- Made the login template respect the ``next`` value.
- Reformatted the code using black and prettier.


`0.8.3`_ (2018-10-08)
~~~~~~~~~~~~~~~~~~~~~

- Stopped using the old ``Widget.render()`` API with ``choices``.


`0.8.2`_ (2018-03-06)
~~~~~~~~~~~~~~~~~~~~~

- Imported ``reverse()`` from ``django.urls`` if available.


`0.8.1`_ (2016-12-19)
~~~~~~~~~~~~~~~~~~~~~

- Fixed the password reset link.


`0.8.0`_ (2016-11-21)
~~~~~~~~~~~~~~~~~~~~~

- Fixed ``SelectWithPicker`` for recent Django versions.


`0.7.0`_ (2016-01-21)
~~~~~~~~~~~~~~~~~~~~~

- Ensured that ``SelectWithPicker`` picks up its choices.
- Added the ``data-reveal`` attribute to modals; Foundation's reveal doesn't
  work without it.
- Stopped loading ``url`` from ``future``.


`0.5.0`_ (2014-01-03)
~~~~~~~~~~~~~~~~~~~~~

- Fixed Python 3 compatibility by using ``force_text`` instead of
  ``unicode``.


`0.4.2`_ (2013-12-06)
~~~~~~~~~~~~~~~~~~~~~

- Made the date picker link easier to click. (#1)


`0.4.1`_ (2013-11-28)
~~~~~~~~~~~~~~~~~~~~~

- Stopped showing non-field errors twice.


`0.4.0`_ (2013-11-28)
~~~~~~~~~~~~~~~~~~~~~

- Styled the form error and warning templates using Foundation.


`0.3.0`_ (2013-11-27)
~~~~~~~~~~~~~~~~~~~~~

- Switched to Foundation Icons 3.


`0.2.0`_ (2013-11-26)
~~~~~~~~~~~~~~~~~~~~~

- Reused ``towel.utils.app_model_label`` to avoid deprecation warnings.


`0.1.2`_ (2013-11-20)
~~~~~~~~~~~~~~~~~~~~~

- Added the chosen static files to the package.


`0.1.1`_ (2013-11-18)
~~~~~~~~~~~~~~~~~~~~~

- Switched to setuptools.
- Made ``password_reset_email.html`` compatible with Django 1.5 and 1.6.


`0.1.0`_ (2013-11-18)
~~~~~~~~~~~~~~~~~~~~~

- Initial release! Ported towel-bootstrap to Zurb Foundation.

.. _0.1.0: https://github.com/matthiask/towel-foundation/commits/v0.1.0
.. _0.1.1: https://github.com/matthiask/towel-foundation/compare/v0.1.0...v0.1.1
.. _0.1.2: https://github.com/matthiask/towel-foundation/compare/v0.1.1...v0.1.2
.. _0.2.0: https://github.com/matthiask/towel-foundation/compare/v0.1.2...v0.2.0
.. _0.3.0: https://github.com/matthiask/towel-foundation/compare/v0.2.0...v0.3.0
.. _0.4.0: https://github.com/matthiask/towel-foundation/compare/v0.3.0...v0.4.0
.. _0.4.1: https://github.com/matthiask/towel-foundation/compare/v0.4.0...v0.4.1
.. _0.4.2: https://github.com/matthiask/towel-foundation/compare/v0.4.1...v0.4.2
.. _0.5.0: https://github.com/matthiask/towel-foundation/compare/v0.4.2...v0.5.0
.. _0.7.0: https://github.com/matthiask/towel-foundation/compare/v0.5.0...v0.7.0
.. _0.8.0: https://github.com/matthiask/towel-foundation/compare/v0.7.0...f32aa12
.. _0.8.1: https://github.com/matthiask/towel-foundation/compare/f32aa12...ffc09c7
.. _0.8.2: https://github.com/matthiask/towel-foundation/compare/ffc09c7...d8d59d6
.. _0.8.3: https://github.com/matthiask/towel-foundation/compare/d8d59d6...a2bcb06
.. _0.30.0: https://github.com/matthiask/towel-foundation/compare/a2bcb06...4541b7b
