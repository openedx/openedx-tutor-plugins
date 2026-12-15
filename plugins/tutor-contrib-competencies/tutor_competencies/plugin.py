from tutor import hooks
from tutormfe.hooks import FRONTEND_APPS


@FRONTEND_APPS.add()
def _add_competencies_app(apps):
    apps["competencies"] = {
        "npm_package": "@openedx/frontend-app-competencies",
        # The app's first release will be a 1.0.0 alpha. Until then, 0.0.0-dev
        # is the version of the package built from source.
        "npm_version": "^1.0.0-alpha || 0.0.0-dev",
        # The package has not been published to NPM yet, so build it from the
        # repository's default branch instead.
        "source": "https://github.com/openedx/frontend-app-competencies.git",
        "enabled": True,
    }
    return apps


# Wire the app into the frontend-base site, both for production and
# development.
hooks.Filters.ENV_PATCHES.add_items(
    [
        (
            "mfe-site-config-imports",
            "import { competenciesApp } from '@openedx/frontend-app-competencies';",
        ),
        (
            "mfe-site-config",
            "addApp(siteConfig, competenciesApp);",
        ),
    ]
)
