---
hide:
  - navigation
---

# AutoLayoutTool

![Λογότυπο AutoLayoutTool](assets/AutoLayoutTool_logo.png){ align=left width=96 }

Το **AutoLayoutTool** είναι ένα πρόσθετο του QGIS που δημιουργεί μια διάταξη εκτύπωσης με ένα κλικ: έναν
χάρτη της επιλεγμένης περιοχής, με υπόμνημα, μπάρα κλίμακας και βέλος βορρά. Το μέγεθος του χάρτη
υπολογίζεται ώστε να γεμίζει τη σελίδα μέσα στα περιθώρια, και ο προσανατολισμός της σελίδας (κατακόρυφος ή
οριζόντιος) ακολουθεί το σχήμα της περιοχής.

[Γρήγορη εκκίνηση](quickstart.md){ .md-button .md-button--primary }
[Εγκατάσταση](install.md){ .md-button }

![Το AutoLayoutTool σε λειτουργία](https://raw.githubusercontent.com/sylsta/AutoLayoutTool/main/AutoLayoutTool/resources/help/AutoLayoutTool_visual_demo.gif)

## Τρεις τρόποι επιλογής της περιοχής

| Λειτουργία | Περιοχή του χάρτη |
|---|---|
| Τρέχουσα έκταση | Ό,τι δείχνει ο χάρτης του QGIS |
| Ορθογώνιο | Ένα ορθογώνιο που σχεδιάζεται στον χάρτη |
| Έκταση επιπέδων | Η έκταση των επιπέδων που επιλέγονται σε μια λίστα, με χώρο γύρω τους |

Δείτε [Δημιουργία διάταξης](usage/create.md) και [Έκταση επιπέδων](usage/layers.md).

## Κύρια χαρακτηριστικά

- Προσανατολισμός σελίδας ανάλογα με το σχήμα της περιοχής· μέγεθος σελίδας από τις ρυθμίσεις ή το
  προεπιλεγμένο μέγεθος του QGIS.
- Χάρτης όσο το δυνατόν μεγαλύτερος μέσα στα περιθώρια, στο κέντρο της σελίδας.
- Υπόμνημα με τα ορατά επίπεδα και τις ομάδες τους, μπάρα κλίμακας σε κατάλληλη μονάδα (m, km, ft, mi),
  βέλος βορρά.
- Γωνία του χάρτη για κάθε στοιχείο, τίτλος υπομνήματος, περιθώριο, όνομα διάταξης και μέγεθος σελίδας
  ρυθμίζονται στις [Ρυθμίσεις](usage/settings.md).
- QGIS 3 και QGIS 4· διεπαφή στα αγγλικά, αραβικά, γαλλικά, ελληνικά, ισπανικά, ιταλικά, κινεζικά,
  πορτογαλικά και ρωσικά.

## Πώς να το αναφέρετε

Αν χρησιμοποιείτε το AutoLayoutTool στην εργασία σας, παρακαλούμε αναφέρετέ το ως εξής:

> Théry, S. *AutoLayoutTool: one-click print layout creator for QGIS* [QGIS plugin]. CNRS, UMR 5281
> ART-Dev. <https://doi.org/10.13140/RG.2.2.25576.55047/1>

Προσθέστε την έκδοση που χρησιμοποιήσατε. Το αρχείο [CITATION.cff](https://github.com/sylsta/AutoLayoutTool/blob/main/CITATION.cff) περιέχει όλα τα
μεταδεδομένα αναφοράς· στο GitHub, το κουμπί *Cite this repository* δίνει την αναφορά σε APA και BibTeX.

Συγγραφέας: Sylvain Théry ([ORCID](https://orcid.org/0000-0001-5511-7343), [HAL](https://cv.hal.science/sylvain-thery),
[Google Scholar](https://scholar.google.fr/citations?user=n4aZu84AAAAJ)).
