# AutoLayoutTool — development tasks
# Run `make help` to list them.

PLUGIN_DIR = AutoLayoutTool
VERSION = $(shell sed -n 's/^version=//p' $(PLUGIN_DIR)/metadata.txt)
ZIPFILE = $(CURDIR)/$(PLUGIN_DIR).$(VERSION).zip
I18N_DIR = $(PLUGIN_DIR)/resources/i18n
# Folder where the zip is unzipped by `make deploy` (a QGIS plugins folder)
DEPLOY_DIR ?= ../plugin_qgis

.PHONY: help install-dev lint test test-qgis changelog i18n-update i18n-compile docs docs-serve zip package deploy clean

help:
	@echo "Please use \`make <target>' where <target> is one of"
	@echo "  install-dev   install development tools and git hooks"
	@echo "  lint          run pre-commit hooks (ruff, formatting...) on every file"
	@echo "  test          run unit tests (no QGIS needed)"
	@echo "  test-qgis     run tests that need QGIS (from a QGIS Python environment)"
	@echo "  changelog     write the changelog of metadata.txt from CHANGELOG.md (with dates)"
	@echo "  i18n-update   update .ts translation files from the sources (pylupdate5)"
	@echo "  i18n-compile  compile .ts files into .qm files (lrelease)"
	@echo "  docs          build the documentation in site/ (stops on any warning)"
	@echo "  docs-serve    preview the documentation on http://127.0.0.1:8000"
	@echo "  zip           build $(ZIPFILE) from the working tree"
	@echo "  package       build the release zip with qgis-plugin-ci (from git HEAD)"
	@echo "  deploy        build the zip and unzip it into DEPLOY_DIR ($(DEPLOY_DIR))"

install-dev:
	python3 -m pip install -U -r requirements/development.txt
	pre-commit install

lint:
	pre-commit run -a

test:
	python3 -m pytest tests/unit

test-qgis:
	python3 -m pytest tests/qgis

changelog:
	python3 scripts/update_metadata_changelog.py

i18n-update:
	python3 scripts/generate_translation_profile.py
	cd $(I18N_DIR) && pylupdate5 -noobsolete -verbose plugin_translation.pro

i18n-compile:
	cd $(I18N_DIR) && for f in *.ts; do lrelease $$f; done

# "python3 -m" puts the repository root on the Python path (help/add_date.py)
docs:
	python3 -m mkdocs build --strict

docs-serve:
	python3 -m mkdocs serve

zip: clean
	rm -f $(ZIPFILE)
	zip -9r $(ZIPFILE) $(PLUGIN_DIR) -x "*__pycache__/*" "*.pyc" "*plugin_translation.pro" "*config/custom.ini"

package:
	qgis-plugin-ci package $(VERSION) --allow-uncommitted-changes

deploy: zip
	mkdir -p $(DEPLOY_DIR)
	rm -rf $(DEPLOY_DIR)/$(PLUGIN_DIR)
	cd $(DEPLOY_DIR) && unzip -o $(ZIPFILE)

clean:
	find . -name "__pycache__" -type d -prune -exec rm -rf {} +
	rm -rf junit coverage.xml .coverage .pytest_cache site
