Competencies plugin for `Tutor <https://docs.tutor.overhang.io>`__
===================================================================

THIS PLUGIN IS EXPERIMENTAL: so is the app it ships, which tracks an unstable
branch.  Don't use it in production.

This plugin adds `frontend-app-competencies
<https://github.com/openedx/frontend-app-competencies>`__, the Open edX
frontend app for competency based education, to the `frontend-base
<https://github.com/openedx/frontend-base>`__ site built by `tutor-mfe
<https://github.com/overhangio/tutor-mfe>`__.

The app is in early development.  See its `development roadmap
<https://github.com/openedx/frontend-app-competencies#development-roadmap>`__
for what's planned.

Implementation
--------------

The plugin registers the app with the ``tutormfe.hooks.FRONTEND_APPS``
filter, then adds it to the site configuration with the
``mfe-site-config-imports`` and ``mfe-site-config`` patches.

The ``@openedx/frontend-app-competencies`` package has not been published to
NPM yet.  Until it is, the plugin sets the app's ``source`` to its git
repository, so the ``mfe`` and ``mfe-dev`` images build it from the ``main``
branch.

Installation
------------

Install directly from Github::

    pip install git+https://github.com/openedx/openedx-tutor-plugins.git#subdirectory=plugins/tutor-contrib-competencies

Alternatively, clone the parent repository locally and install it from the
checkout::

    git clone https://github.com/openedx/openedx-tutor-plugins.git
    cd openedx-tutor-plugins/plugins/tutor-contrib-competencies
    pip install -e .

Usage
-----

Enable the plugin::

    tutor plugins enable competencies

Then rebuild the MFE images and restart the environment, so that the site
is built with the app in it::

    tutor images build mfe mfe-dev
    tutor local launch

Development
-----------

To work on the app itself, bind-mount a local checkout of it.  It becomes a
workspace package of the site in the ``mfe-dev`` container, which rebuilds it
on change::

    tutor mounts add /path/to/frontend-app-competencies
    tutor dev launch

Uninstallation
--------------

To disable the plugin, and rebuild the site without the app::

    tutor plugins disable competencies
    tutor images build mfe mfe-dev
    tutor local launch

License
-------

This software is licensed under the terms of the AGPLv3.
