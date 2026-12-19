# Réglages

Ouvrir les réglages avec le bouton **réglages** ![](../assets/button_config.png){ width=20 } de la barre
d'outils, **Extensions → AutoLayoutTool → Configuration personnalisée de AutoLayoutTool**, ou
++ctrl+"*"++.

## Options de mise en page

| Réglage | Par défaut | Rôle |
|---|---|---|
| Flèche nord | Coin supérieur gauche | Coin de la carte où placer la flèche du nord, ou *Aucune* |
| Échelle | Coin supérieur droit | Coin de la barre d'échelle, ou *Aucune* |
| Légende | Coin inférieur gauche | Coin de la légende, ou *Aucune* |
| Titre de la légende | Légende | Titre affiché en haut de la légende |
| Marge (mm) | 10 | Espace minimal entre la carte et le bord de la page (0 à 200 mm) |
| Nom de la mise en page | Mise en page automatique | Nom des mises en page créées |
| Taille de la mise en page | Format par défaut de QGIS | Format de page (A4, A3, Letter…) ; *Format par défaut de QGIS* utilise le format que QGIS donne aux nouvelles mises en page, indiqué entre parenthèses |
| Échelle de la carte arrondie | oui | Arrondit l'échelle à la valeur supérieure : 1:25 000, 1:50 000… La carte garde sa taille et montre un peu plus que la zone choisie |
| Légende limitée à ce que montre la carte | oui | Masque les symboles et les couches qui ne sont pas visibles sur la carte |

Le titre de légende et le nom de mise en page par défaut s'affichent dans la langue de QGIS. Une fois
modifiés, ils sont conservés tels quels.

Deux éléments ne peuvent pas partager un coin : choisir un coin déjà utilisé met l'autre élément sur
*Aucune*.

Quand la marge ne laisse pas de place à la carte sur le format choisi, aucune mise en page n'est créée
et un message l'indique.

## Options de l'interface

**Afficher l'icône de configuration dans la barre d'outils** et **Afficher l'icône d'aide dans la barre
d'outils** masquent ou affichent ces deux boutons. Les entrées du menu restent disponibles.

## Enregistrer les réglages

- **OK** applique les réglages jusqu'à la fermeture de QGIS.
- **Enregistrer les valeurs** les garde pour les sessions suivantes. Ils sont stockés dans votre profil
  QGIS : les mises à jour de l'extension les conservent.
- **Restaurer les valeurs par défaut** remet les valeurs par défaut dans la fenêtre ; les valeurs
  enregistrées sont supprimées au clic sur **OK**, et conservées si l'on clique sur **Annuler**.

La fenêtre s'ouvre sur les réglages en cours, y compris ceux appliqués avec **OK** sans être
enregistrés ; **Annuler** n'y change rien.

## Aide visuelle

Le bouton **aide** ![](../assets/button_help.png){ width=20 } de la barre d'outils, **Extensions → AutoLayoutTool → Aide
visuelle de AutoLayoutTool** ou ++ctrl+shift+f4++ montre une
animation de l'extension au travail.

## Aide en ligne

**Extensions → AutoLayoutTool → Aide en ligne d'AutoLayoutTool** ouvre cette documentation dans le
navigateur web, dans la langue de QGIS si elle est disponible, en anglais sinon.
La même entrée se trouve dans le menu de QGIS **Aide → Extensions → AutoLayoutTool**.
