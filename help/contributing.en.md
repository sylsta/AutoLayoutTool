# Contributing

Bug reports, ideas and merge requests are welcome. Report bugs on the
[issue tracker](https://github.com/sylsta/AutoLayoutTool/issues), with the content of the QGIS log
(**View → Panels → Log Messages**, tab *AutoLayoutTool*) when relevant.

## Repositories

The main repository is on [GitLab Huma-Num](https://gitlab.huma-num.fr/sthery/AutoLayoutTool). Its CI
mirrors `main` to [GitHub](https://github.com/sylsta/AutoLayoutTool): commit to GitLab, not to GitHub.

## Branches

- `main`: the version about to be released, then the released one. Bug fixes only.
- `dev`: the next version, with the new features.

A bug fix goes to `main`, then `main` is merged into `dev`. `dev` is merged into `main` only once the
version of `main` is released. New features increase the second number (2.7.0), bug fixes the third
one (2.6.1).

## Repository layout

The layout is the one of [OsmAnd bridge](https://gitlab.huma-num.fr/sthery/OsmAnd_bridge), itself
based on the [Oslandia QGIS plugin template](https://oslandia.gitlab.io/qgis/template-qgis-plugin/).

```text
AutoLayoutTool/              the QGIS plugin itself (this folder is what ends up in the zip)
├── __init__.py              classFactory
├── __about__.py             metadata read from metadata.txt (title, version, URLs...)
├── metadata.txt
├── plugin_main.py           AutoLayoutTool class: menus, toolbar, the three modes, messages
├── core/                    geometry.py: page, map size, positions (pure Python, no QGIS);
│                            layers.py: extent of layers; layout_builder.py: layout elements
├── gui/                     settings and layers dialogs, visual help, rectangle map tool
├── toolbelt/                settings (QgsSettings), Qt5/Qt6 and QGIS 3/4 compatibility
└── resources/               icons, translations (i18n), default settings, visual help
tests/
├── unit/                    tests that do not need QGIS
└── qgis/                    tests that need QGIS
help/                        this documentation (MkDocs + Material, published on Read the Docs)
scripts/                     development scripts
requirements/                Python dependencies for development, tests, packaging, documentation
```

## Development environment

```bash
python3 -m venv .venv --system-site-packages   # system site packages give access to PyQGIS
source .venv/bin/activate
make install-dev                               # tools + git hooks (pre-commit)
```

To load the plugin in QGIS from your clone, link the package folder into the plugins folder of your
QGIS profile, e.g. on Linux:

```bash
ln -s "$PWD/AutoLayoutTool" ~/.local/share/QGIS/QGIS3/profiles/default/python/plugins/AutoLayoutTool
```

The *Plugin Reloader* plugin reloads it after a change.

## Code style

Code is linted and formatted with [ruff](https://docs.astral.sh/ruff/) (configuration in `ruff.toml`),
run by [pre-commit](https://pre-commit.com/) on every commit:

```bash
make lint
```

- Supported versions: QGIS 3.0 (Qt5, Python 3.6) to 4.99 (Qt6). Check the QGIS API in its source code.
- Keep Qt5 and Qt6 compatibility: add the constants that differ to
  `toolbelt/qgis_compat.py`, which tries the Qt6 scoped enum (or the current QGIS enum) first, then
  falls back to the former one.
- Keep the logic that does not need QGIS in `core/geometry.py`, so that it can be unit tested.

## Tests

```bash
make test        # unit tests, no QGIS needed
make test-qgis   # tests that need QGIS, from a QGIS Python environment
```

The GitLab CI runs the unit tests, and the QGIS tests in the `qgis/qgis` Docker images of the oldest
supported version (3.0) and of the latest one.

## Translations

### Plugin interface

The interface is translated with Qt Linguist files, in `AutoLayoutTool/resources/i18n/`:

```bash
make i18n-update    # update the .ts files from the code (pylupdate5)
                    # translate the .ts files (Qt Linguist)
make i18n-compile   # compile them into .qm files (lrelease)
```

- In a class, use `self.tr("...")`: the context is the class name.
- The messages of the plugin are written in `plugin_main.py` (context `AutoLayoutTool`): the modules
  of `core/` return results and show no message.
- Never pass an f-string to `tr()`. Use placeholders: `self.tr("Layer '%s' ...") % name`, and keep
  the placeholders unchanged in the translations.
- Language codes are the two-letter ISO 639-1 codes used by QGIS (`el` for Greek).

### Documentation

Each page of `help/` exists in English (`page.en.md`) and may exist in the other languages
(`page.fr.md`, `page.es.md`…). A page that is not translated is shown in English.

## Documentation

The documentation is built with [MkDocs](https://www.mkdocs.org/), the
[Material](https://squidfunk.github.io/mkdocs-material/) theme and the
[static-i18n](https://ultrabug.github.io/mkdocs-static-i18n/) plugin, and published on
[Read the Docs](https://autolayouttool.readthedocs.io/) at every push.

```bash
python3 -m pip install -r requirements/documentation.txt
make docs           # build the site in site/, stops on any warning
make docs-serve     # preview on http://127.0.0.1:8000 with live reload
```

MkDocs is pinned below version 2, which does not work with Material.

## Release

1. In `CHANGELOG.md`, change the title `## X.Y.Z - Unreleased` into `## X.Y.Z - YYYY-MM-DD` and set
   `version=X.Y.Z` in `metadata.txt`. Inside the section, use `Added:`, `Changed:`, `Fixed:`… lines,
   not `###` headings. Then run `make changelog`: it writes the `changelog` of `metadata.txt` from
   `CHANGELOG.md`, with the release dates (a unit test fails when they differ, or when the version of
   `metadata.txt` is not the last one of `CHANGELOG.md`).
2. Commit and push, wait for a green pipeline, then tag `X.Y.Z` (three numbers, no `v`) and push the
   tag to GitLab Huma-Num.
3. The CI builds the zip with [qgis-plugin-ci](https://opengisch.github.io/qgis-plugin-ci/)
   (`package` job) and creates the GitLab release of the tag (`release:gitlab` job). Once lint, unit
   tests and package have passed, the `sync_tag_with_github` job copies the tag to the GitHub mirror,
   where the `Release on plugins.qgis.org` workflow creates the GitHub release and publishes the
   plugin (the runners of Huma-Num cannot reach plugins.qgis.org). Details in `PUBLISHING.md`.

Locally: `make zip` builds a zip from the working tree, `make package` builds it with qgis-plugin-ci,
`make deploy` unzips it into a QGIS plugins folder.
