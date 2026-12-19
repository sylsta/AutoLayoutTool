# Contribuer

Les signalements de bugs, idées et demandes de fusion sont les bienvenus. Signaler les bugs sur le
[gestionnaire de tickets](https://github.com/sylsta/AutoLayoutTool/issues), avec le contenu du
journal de QGIS (**Vue → Panneaux → Journal des messages**, onglet *AutoLayoutTool*) si utile.

## Dépôts

Le dépôt de référence est sur [GitLab Huma-Num](https://gitlab.huma-num.fr/sthery/AutoLayoutTool). Sa
CI recopie `main` sur [GitHub](https://github.com/sylsta/AutoLayoutTool) : commiter sur GitLab, pas
sur GitHub.

## Branches

- `main` : la version sur le point d'être publiée, puis la version publiée. Corrections de bugs seulement.
- `dev` : la version suivante, avec les nouvelles fonctionnalités.

Une correction se fait sur `main`, puis `main` est fusionnée dans `dev`. `dev` n'est fusionnée dans
`main` qu'une fois la version de `main` publiée. De nouvelles fonctionnalités augmentent le deuxième
nombre (2.7.0), des corrections le troisième (2.6.1).

## Organisation du dépôt

L'organisation est celle d'[OsmAnd bridge](https://gitlab.huma-num.fr/sthery/OsmAnd_bridge), elle-même
tirée du [modèle d'extension QGIS d'Oslandia](https://oslandia.gitlab.io/qgis/template-qgis-plugin/).

```text
AutoLayoutTool/              l'extension QGIS elle-même (ce dossier est ce qui part dans le zip)
├── __init__.py              classFactory
├── __about__.py             métadonnées lues dans metadata.txt (titre, version, URL...)
├── metadata.txt
├── plugin_main.py           classe AutoLayoutTool : menus, barre d'outils, les trois modes, messages
├── core/                    geometry.py : page, taille de la carte, positions (Python pur, sans QGIS) ;
│                            layers.py : emprise de couches ; layout_builder.py : éléments de la mise en page
├── gui/                     fenêtres de réglages et des couches, aide visuelle, outil rectangle
├── toolbelt/                réglages (QgsSettings), compatibilité Qt5/Qt6 et QGIS 3/4
└── resources/               icônes, traductions (i18n), réglages par défaut, aide visuelle
tests/
├── unit/                    tests sans QGIS
└── qgis/                    tests avec QGIS
help/                        cette documentation (MkDocs + Material, publiée sur Read the Docs)
scripts/                     scripts de développement
requirements/                dépendances Python : développement, tests, paquet, documentation
```

## Environnement de développement

```bash
python3 -m venv .venv --system-site-packages   # les paquets du système donnent accès à PyQGIS
source .venv/bin/activate
make install-dev                               # outils + crochets git (pre-commit)
```

Pour charger l'extension dans QGIS depuis votre clone, lier le dossier du paquet dans le dossier des
extensions de votre profil QGIS, par exemple sous Linux :

```bash
ln -s "$PWD/AutoLayoutTool" ~/.local/share/QGIS/QGIS3/profiles/default/python/plugins/AutoLayoutTool
```

L'extension *Plugin Reloader* la recharge après une modification.

## Style du code

Le code est vérifié et formaté par [ruff](https://docs.astral.sh/ruff/) (configuration dans
`ruff.toml`), lancé par [pre-commit](https://pre-commit.com/) à chaque commit :

```bash
make lint
```

- Versions prises en charge : QGIS 3.0 (Qt5, Python 3.6) à 4.99 (Qt6). Vérifier l'API de QGIS dans ses
  sources.
- Garder la compatibilité Qt5 et Qt6 : ajouter les constantes qui diffèrent dans
  `toolbelt/qgis_compat.py`, qui essaie d'abord l'énumération Qt6 (ou l'énumération QGIS actuelle),
  puis l'ancienne.
- Garder la logique qui n'a pas besoin de QGIS dans `core/geometry.py`, pour pouvoir la tester sans
  QGIS.

## Tests

```bash
make test        # tests unitaires, sans QGIS
make test-qgis   # tests qui ont besoin de QGIS, depuis un environnement Python de QGIS
```

La CI GitLab lance les tests unitaires, et les tests QGIS dans les images
Docker `qgis/qgis` de la plus ancienne version prise en charge (3.0) et de la dernière.

## Traductions

### Interface de l'extension

L'interface est traduite avec des fichiers Qt Linguist, dans `AutoLayoutTool/resources/i18n/` :

```bash
make i18n-update    # met à jour les fichiers .ts d'après le code (pylupdate5)
                    # traduire les fichiers .ts (Qt Linguist)
make i18n-compile   # les compile en fichiers .qm (lrelease)
```

- Dans une classe, utiliser `self.tr("...")` : le contexte est le nom de la classe.
- Les messages de l'extension sont écrits dans `plugin_main.py` (contexte `AutoLayoutTool`) : les
  modules de `core/` renvoient des résultats et n'affichent aucun message.
- Ne jamais passer une f-string à `tr()`. Utiliser des marqueurs : `self.tr("Layer '%s' ...") % nom`,
  et garder les marqueurs tels quels dans les traductions.
- Les codes de langue sont les codes ISO 639-1 à deux lettres utilisés par QGIS (`el` pour le grec).

### Documentation

Chaque page de `help/` existe en anglais (`page.en.md`) et peut exister dans les autres langues
(`page.fr.md`, `page.es.md`…). Une page non traduite est affichée en anglais.

## Documentation

La documentation est construite avec [MkDocs](https://www.mkdocs.org/), le thème
[Material](https://squidfunk.github.io/mkdocs-material/) et l'extension
[static-i18n](https://ultrabug.github.io/mkdocs-static-i18n/), et publiée sur
[Read the Docs](https://autolayouttool.readthedocs.io/) à chaque push.

```bash
python3 -m pip install -r requirements/documentation.txt
make docs           # construit le site dans site/, s'arrête au moindre avertissement
make docs-serve     # aperçu sur http://127.0.0.1:8000, rechargé à chaque modification
```

MkDocs est limité aux versions antérieures à la 2, qui ne fonctionne pas avec Material.

## Publication

La procédure complète est dans `PUBLISHING.md` (en français). En résumé :

1. Dans `CHANGELOG.md`, remplacer le titre `## X.Y.Z - Unreleased` par `## X.Y.Z - AAAA-MM-JJ`, mettre
   `version=X.Y.Z` dans `metadata.txt`, puis lancer `make changelog`.
2. Commiter et pousser, attendre un pipeline vert, puis poser le tag `X.Y.Z` (trois nombres, sans `v`)
   et le pousser sur GitLab Huma-Num.
3. La CI fabrique le zip et crée la release GitLab, puis recopie le tag sur GitHub, où un workflow crée
   la release GitHub et publie l'extension sur plugins.qgis.org.

En local : `make zip` fabrique un zip depuis la copie de travail, `make package` le fabrique avec
qgis-plugin-ci, `make deploy` le décompresse dans un dossier d'extensions QGIS.
