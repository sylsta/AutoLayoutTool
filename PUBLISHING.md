# Publier une version d'AutoLayoutTool

Procédure pour publier la version `X.Y.Z` (exemple : `2.6.0`). Toutes les commandes se lancent à la
racine du dépôt local, dans l'environnement de développement (`make install-dev` la première fois).

Le dépôt de référence est **GitLab Huma-Num** (`origin`). GitHub n'est qu'un miroir mis à jour par la
CI : on ne pousse jamais dessus.

Qui fait quoi :

- **GitLab** teste, fabrique le zip et crée la release GitLab. Le job `sync_with_github` recopie
  `main` et `dev` sur GitHub à chaque push, une fois `lint` et `test:unit` passés ; le job
  `sync_tag_with_github` y recopie le tag, seulement une fois `lint`, `test:unit` et `package` passés.
- **GitHub** reçoit le tag, ce qui lance le workflow `.github/workflows/release.yml` : il crée la
  release GitHub (notes du CHANGELOG et zip) et publie sur plugins.qgis.org, car les runners de
  Huma-Num n'ont pas d'accès Internet (`Network is unreachable`).

Sans approbation demandée sur GitHub (étape 0), tout est automatique après `git push origin X.Y.Z` :
le zip part sur plugins.qgis.org sans avoir été testé à la main. Avec approbation, la publication
attend qu'on ait testé le zip (étape 5).

## Branches : `main` et `dev`

- `main` : la version sur le point d'être publiée. Corrections de bugs seulement ; les tags se posent
  ici.
- `dev` : la version suivante. La CI la teste et la recopie sur GitHub, mais ne publie rien.

Sur `dev`, la version de `metadata.txt` est `X.Y.dev` (par exemple `2.7.dev`), pour reconnaître dans QGIS
une version en développement. Elle devient `X.Y.0` à l'étape 1, au moment de publier : un test bloque
la publication si le tag et la version de `metadata.txt` diffèrent.

Sur GitLab, les deux branches doivent être protégées (*Settings → Repository → Protected branches*) :
`GITHUB_TOKEN` n'est transmis qu'aux branches protégées. Les autres branches ne sont pas recopiées.

Créer `dev` (une seule fois) :

```
git checkout main
git pull
git checkout -b dev
git push -u origin dev
```

Reporter dans `dev` ce qui a changé sur `main` (correction, version publiée) :

```
git checkout dev
git pull
git merge main
git push
```

Après une publication, `git merge` signale deux conflits :

- `CHANGELOG.md` : garder la section de la version suivante et le titre daté ;
- `AutoLayoutTool/metadata.txt` : garder `version=X.Y.dev` et le nouveau `changelog`.

Puis `git add -A`, `git commit` et `git push`.

Quand la version de `main` est publiée et que la suivante est prête :

```
git checkout main
git pull
git merge dev
git push
```

passer aussitôt `dev` à la version suivante (`version=X.Y.dev`), puis suivre la procédure sur `main` à
partir de l'étape 1. **Ne pas fusionner `dev` dans `main` avant la
publication de la version de `main`** : les nouveautés partiraient avec elle.

## Mise en place initiale (une seule fois)

AutoLayoutTool était hébergé sur GitHub seulement. Ces étapes font de GitLab Huma-Num le dépôt de
référence, en gardant tout l'historique ; GitHub devient le miroir.

1. **Créer le projet GitLab** `sthery/AutoLayoutTool` sur gitlab.huma-num.fr, **vide** (sans README)
   et **public** : le job de recopie le clone sans identifiants.
2. **Y pousser tout l'historique**, depuis le dépôt GitHub :

   ```
   git clone --mirror https://github.com/sylsta/AutoLayoutTool.git
   cd AutoLayoutTool.git
   git push https://gitlab.huma-num.fr/sthery/AutoLayoutTool.git 'refs/heads/*:refs/heads/*' 'refs/tags/*:refs/tags/*'
   ```

   Seulement les branches et les tags : un clone `--mirror` de GitHub contient aussi les références
   des pull requests (`refs/pull/*`), inutiles sur GitLab.

   Puis, dans le dépôt de travail habituel, faire pointer `origin` vers GitLab :

   ```
   git remote set-url origin https://gitlab.huma-num.fr/sthery/AutoLayoutTool.git
   git fetch origin
   git branch -u origin/main main
   ```

3. **Jeton de recopie vers GitHub** (`GITHUB_TOKEN`) :

   - GitHub, réglages du compte → *Developer settings → Personal access tokens → Fine-grained
     tokens → Generate new token* : *Repository access* : **Only select repositories**,
     `sylsta/AutoLayoutTool` ; *Permissions* : **Contents** et **Workflows** en *Read and write*
     (sans *Workflows*, GitHub refuse un push qui modifie `.github/workflows/`) ;
   - GitLab → *Settings → CI/CD → Variables* : variable `GITHUB_TOKEN`, valeur du jeton.
     *Type* : **Variable** ; *Visibility* : **Masked** ; **Protect variable** coché ; *Expand variable
     reference* décoché ;
   - GitLab → *Settings → Repository → Protected branches* : protéger `main` et `dev` (*Allowed to merge* et
     *Allowed to push and merge* : *Maintainers*, *Allowed to force push* désactivé). Sans cela, la
     variable protégée n'est pas transmise et le job échoue (« GITHUB_TOKEN is empty ») ;
   - noter la date d'expiration du jeton : une fois expiré, la recopie échoue (« Authentication
     failed »). Créer alors un nouveau jeton et remplacer la valeur de la variable.

   Pour tester : *Build → Pipelines → Run pipeline* sur `main`. Un nouveau pipeline, pas *Retry* :
   GitLab décide à la création d'un pipeline s'il reçoit les variables protégées, et un job relancé
   garde la décision d'origine.

   Si la recopie se faisait avec l'ancienne clé SSH : une fois le test réussi, supprimer la variable
   `GITHUB_SSH_KEY` sur GitLab et la clé de déploiement sur GitHub (*Settings → Deploy keys*).

4. **Read the Docs**, branché sur le **miroir GitHub** (Read the Docs ne sait pas se connecter au GitLab
   de Huma-Num ; le miroir est à jour une fois `lint` et `test:unit` passés) :

   - [readthedocs.org](https://readthedocs.org) → *Add project* → `sylsta/AutoLayoutTool` ; adresse
     du projet : `autolayouttool` (celle de `__about__.py` et de `mkdocs.yml`) ;
   - ne pas modifier `.readthedocs.yaml` : il décrit une construction **MkDocs** (le modèle proposé par
     Read the Docs est pour Sphinx, et échoue) ;
   - si Read the Docs ne peut pas créer le webhook (« Unable to attach webhook ») : dans le projet,
     *Paramètres → Intégrations → Ajouter une intégration → GitHub incoming webhook* ; puis sur
     GitHub, *Settings → Webhooks → Add webhook* : l'URL et le secret donnés par Read the Docs,
     *Content type* `application/json`, événement *Pushes* (un webhook est un réglage du dépôt, pas
     un commit : la recopie depuis GitLab n'y touche pas) ;
   - désactiver la version `stable` jusqu'à la première version publiée avec la documentation
     (*Versions → stable → Configurer → Active*) : elle est construite depuis le dernier tag, et les
     anciens tags n'ont pas de documentation.

5. À partir de là, **ne plus jamais pousser sur GitHub** : à chaque push sur `main` ou
   `dev`, le job `sync_with_github` y remplace la branche par celle de GitLab. Les issues restent sur GitHub.

Puis faire les réglages de l'étape 0.

## 0. Une seule fois : préparer GitLab et GitHub

Dans le projet GitLab Huma-Num :

1. *Settings → Repository → Protected tags* : protéger le motif `*.*.*` (*Create wildcard*). GitLab ne
   connaît que le joker `*` : `[0-9]*` n'y protège aucun tag. La variable `GITHUB_TOKEN` (miroir) est
   *Protected* : elle n'est transmise qu'aux branches et tags protégés.

Sur GitHub, dans `sylsta/AutoLayoutTool` :

1. *Settings → Actions → General* : Actions autorisées.
2. *Settings → Environments → New environment* : nom `plugins.qgis.org` (exactement), puis :
   - *Required reviewers* : soi-même, pour approuver chaque publication ; sans, la publication est
     automatique ;
   - *Deployment branches and tags* : *Selected branches and tags*, règle de **tag** `[0-9]*` ;
   - *Environment secrets* : `OSGEO_USER_NAME` et `OSGEO_USER_PASSWORD` (identifiants OSGeo, ceux
     de plugins.qgis.org).

## 1. Préparer la version

1. Se mettre à jour :

   ```
   git checkout main
   git pull
   ```

2. Dans `CHANGELOG.md`, remplacer le titre `## X.Y.Z - Unreleased` par celui-ci (ou ajouter la section
   juste après la ligne `<!-- --8<-- [start:changelog] -->`) :

   ```
   ## X.Y.Z - AAAA-MM-JJ

   Added:

   - ...

   Fixed:

   - ...
   ```

   Rester concis : une ligne courte par changement visible par l'utilisateur.
   Des lignes `Added:`, `Changed:`, `Fixed:`, jamais de titres `###`. Ne pas toucher aux deux balises
   `<!-- --8<-- ... -->` : la documentation en a besoin.

3. Dans `AutoLayoutTool/metadata.txt`, mettre `version=X.Y.Z` (trois nombres : le workflow GitHub ne
   réagit qu'aux tags `X.Y.Z`).

   Dans `CITATION.cff`, mettre la même version et la date de la section du CHANGELOG :
   `version: "X.Y.Z"` et `date-released: "AAAA-MM-JJ"` (`make test` vérifie les deux).

4. Recopier le CHANGELOG dans `metadata.txt` (avec les dates) :

   ```
   make changelog
   ```

5. Si des textes de l'interface ont changé, mettre à jour et compiler les traductions :

   ```
   make i18n-update      # si du code ou un .ui a changé
   make i18n-compile     # toujours avant une version : les .qm livrés
   ```

## 2. Vérifier en local

```
make lint             # pre-commit : ruff, fins de fichier, espaces...
make test             # tests unitaires, dont la cohérence CHANGELOG.md / metadata.txt
make docs             # la documentation se construit sans avertissement
make deploy           # installe le zip dans DEPLOY_DIR pour un essai dans QGIS
```

Pour `make deploy`, régler le dossier des extensions de QGIS, par exemple
`make deploy DEPLOY_DIR=~/.local/share/QGIS/QGIS3/profiles/default/python/plugins`, puis relancer
QGIS et créer une mise en page dans chacun des trois modes.

## 3. Pousser et attendre la CI

```
git add -A
git commit -m "Version X.Y.Z"
git push origin main
```

Attendre que le pipeline de `main` soit **vert** : `lint`, `test:unit`, et vérifier aussi `test:qgis`
et `docs` (ils ne bloquent pas le pipeline, mais doivent passer).

## 4. Poser le tag

```
git tag -a X.Y.Z -m "Version X.Y.Z"
git push origin X.Y.Z
```

Le tag s'appelle `X.Y.Z`, **sans `v`** : les jobs de publication ne partent que pour un tag de cette
forme, et la CI passe son nom tel quel à qgis-plugin-ci.

## 5. Vérifier ce que produit la CI

Dans *Build → Pipelines*, le pipeline du tag lance `lint`, les tests, puis :

- `package` : fabrique `AutoLayoutTool.X.Y.Z.zip` et contrôle le `metadata.txt` qu'il contient
  (version, changelog) ;
- `release:gitlab` : crée la release GitLab, avec les notes de la version et un lien direct vers le
  zip ;
- `sync_tag_with_github` : recopie le tag sur GitHub, si `lint`, `test:unit` et `package` sont
  passés ; sinon le tag reste sur GitLab et rien n'est publié.

Récupérer le zip **seul** (le bouton « Télécharger » d'un job donne un zip contenant le zip) :

- *Deploy → Releases → X.Y.Z*, lien `AutoLayoutTool.X.Y.Z.zip` (pas les « Source code », qui sont des
  archives du dépôt) ;
- ou l'URL directe
  `https://gitlab.huma-num.fr/sthery/AutoLayoutTool/-/jobs/artifacts/X.Y.Z/raw/AutoLayoutTool.X.Y.Z.zip?job=package`.

Puis vérifier :

1. dans le zip, `AutoLayoutTool/metadata.txt` : `version=X.Y.Z` et le `changelog` avec les dates ;
2. dans QGIS : *Extensions → Installer/Gérer les extensions → Installer depuis un ZIP*, puis une
   mise en page dans chacun des trois modes.

## 6. Release GitHub et plugins.qgis.org

Sur GitHub, *Actions → Release on plugins.qgis.org*, ouvrir l'exécution du tag `X.Y.Z` (elle part
dès que le job `sync_tag_with_github` est passé) :

1. `package` refait le zip à partir du même tag, avec le même outil : contenu identique à celui de
   GitLab ;
2. `github-release` crée la release GitHub `X.Y.Z` : notes de la section du `CHANGELOG.md`, zip
   joint. Relancé, il met à jour la release existante ;
3. `publish` envoie le zip sur plugins.qgis.org. Avec approbation : *Review deployments →
   plugins.qgis.org → Approve and deploy*, une fois le zip de GitLab testé (étape 5) ; *Reject*
   l'annule.

Pas d'exécution pour le tag ? GitHub n'en lance pas quand plus de trois tags arrivent d'un coup.
La lancer à la main : *Run workflow*, champ *Tag* = `X.Y.Z`. De même pour refaire seulement la
release GitHub d'une version déjà publiée : *Run workflow*, puis *Reject* sur `publish` (ou laisser
échouer : plugins.qgis.org refuse une version déjà publiée).

Le journal du job `publish` affiche les variables de proxy présentes et les adresses de
plugins.qgis.org, puis `Uploaded: plugin …, version …`. En cas d'échec :

- `OSGEO_USER_NAME and OSGEO_USER_PASSWORD are empty` : secrets absents de l'environnement
  `plugins.qgis.org` (étape 0) ;
- `HTTP error 401` ou `403` : identifiants OSGeo faux ;
- `Refused by the server: …` : le message de plugins.qgis.org (version déjà publiée,
  `metadata.txt` refusé…) ;
- `Connection failed: …` : plugins.qgis.org injoignable ; réessayer plus tard
  (*Re-run failed jobs*).

Selon le statut du compte sur plugins.qgis.org, la version est visible tout de suite ou après
validation par un modérateur.

### `GITHUB_TOKEN is empty` dans `sync_tag_with_github`

Le tag n'est pas protégé : rien n'a été publié, et le tag reste bon. Corriger le motif (étape 0), puis :

1. supprimer la release GitLab, si elle a été créée (*Deploy → Releases → X.Y.Z → Edit → Delete*) : le
   nouveau pipeline la recrée ;
2. *Build → Pipelines → New pipeline*, avec le tag `X.Y.Z`. Pas *Retry* : le job garderait l'ancien statut.

## Revenir en arrière

### Avant la publication sur plugins.qgis.org : refaire le tag

Le tag est faux, ou la version doit être corrigée :

0. Sur GitHub, si l'exécution du tag attend l'approbation : *Review deployments → Reject*.
1. Supprimer la release GitLab, si elle a été créée : *Deploy → Releases → X.Y.Z → Edit → Delete*
   (sinon GitLab refuse de recréer une release du même nom).
2. Supprimer le tag, en local et sur GitLab :

   ```
   git tag -d X.Y.Z
   git push origin :refs/tags/X.Y.Z
   ```

   Un tag protégé peut être refusé par `git push` : le supprimer alors dans *Code → Tags → X.Y.Z →
   Delete tag*.
3. Corriger, commiter, pousser, attendre un pipeline vert (étapes 1 à 3).
4. Reposer le tag sur le nouveau commit (étape 4) :

   ```
   git pull
   git tag -a X.Y.Z -m "Version X.Y.Z"
   git push origin X.Y.Z
   ```

Le pipeline du nouveau tag le recopie sur GitHub, à la place de l'ancien, quand les tests sont
passés ; le workflow met à jour la release GitHub et relance la publication.

Pour abandonner la version (pas de nouveau tag), supprimer aussi sur GitHub la release (*Releases →
X.Y.Z → Delete*) puis le tag (*Tags → X.Y.Z → Delete*) : le miroir ne recopie plus les
suppressions de tags.

### Après la publication sur plugins.qgis.org : nouvelle version

plugins.qgis.org refuse de republier un numéro de version : ne pas déplacer le tag. Publier une
version corrective `X.Y.(Z+1)` en reprenant la procédure depuis l'étape 1.

Pour retirer une version publiée défectueuse : sur plugins.qgis.org, page de l'extension, onglet des
versions, la supprimer (ou la marquer comme non approuvée) ; les utilisateurs se voient alors
proposer la version précédente.

### Release GitLab à la main

Si le job `release:gitlab` a échoué (ou pour une ancienne version) : *Deploy → Releases → Create a
new release* :

1. *Tag name* : `X.Y.Z` (le tag existant) ;
2. *Release title* : `AutoLayoutTool X.Y.Z` ;
3. *Release notes* : coller la section `X.Y.Z` du `CHANGELOG.md` (sans la ligne `## X.Y.Z - …`) ;
4. *Release assets → Add another link* : URL
   `https://gitlab.huma-num.fr/sthery/AutoLayoutTool/-/jobs/artifacts/X.Y.Z/raw/AutoLayoutTool.X.Y.Z.zip?job=package`,
   titre `AutoLayoutTool.X.Y.Z.zip`, type *Package* ;
5. *Create release*.

Le lien ne marche que si le job `package` du tag a réussi (son zip est gardé sans limite). Sinon,
relancer `package` dans le pipeline du tag, ou joindre le zip fabriqué en local (`make package`)
dans les notes (*Attach a file*).

### Annuler la version avant le tag

Rien n'est publié tant que le tag n'est pas poussé : annuler le commit de version avec

```
git revert <commit>
git push origin main
```

(`git revert` plutôt que `git reset` : `main` est déjà poussée et recopiée sur GitHub.)
