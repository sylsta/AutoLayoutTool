# Prise en main

1. Ouvrir un projet QGIS et zoomer sur la zone à imprimer.
2. Cliquer sur le bouton **Création d'une mise en page basée sur l'extension courante du projet** de la
   barre d'outils AutoLayoutTool, ou appuyer sur ++ctrl+exclam++.
3. La mise en page s'ouvre dans le composeur, prête à être imprimée ou exportée.

La mise en page contient :

- la carte, aussi grande que possible dans les marges (10 mm par défaut), centrée sur la page ;
- la légende, avec les couches et groupes visibles (coin inférieur gauche par défaut) ;
- la barre d'échelle, en mètres, kilomètres, pieds ou miles selon la carte (coin supérieur droit par
  défaut) ;
- la flèche du nord (coin supérieur gauche par défaut).

La page est en paysage quand la zone est plus large que haute, en portrait sinon.

!!! tip "Une mise en page du même nom existe déjà"
    La mise en page s'appelle *Mise en page automatique* par défaut. Si une mise en page de ce nom existe déjà,
    AutoLayoutTool demande s'il faut la supprimer ou créer *Mise en page automatique (1)*.

Pour cadrer la carte autrement, dessiner un rectangle ou utiliser l'emprise de couches : voir
[Créer une mise en page](usage/create.md). Pour déplacer les éléments, changer la marge, le format de
page ou les noms, voir [Réglages](usage/settings.md).
