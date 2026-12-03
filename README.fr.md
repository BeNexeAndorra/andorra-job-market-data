# Données du marché du travail en Andorre

[English](README.md) · [Català](README.ca.md) · [Español](README.es.md) · **Français**

Statistiques ouvertes et mises à jour chaque jour sur les offres d'emploi en Andorre : combien sont actives, dans quels secteurs et paroisses, et quels salaires sont publiés. Elles sont produites à partir des données ouvertes de [feinandorra.com](https://feinandorra.com/fr/), le moteur de recherche d'emploi d'Andorre, qui réunit sans doublons les offres des entreprises, du Servei d'Ocupació, des administrations, du BOPA et des portails locaux.

## Derniers chiffres

<!-- stats:start -->
| | |
|---|---|
| Date | 2026-12-03 |
| Offres d'emploi actives | 1 309 |
| Nouvelles ces 7 derniers jours | 144 |
| Salaire brut mensuel médian (publié) | 1 710 € (P25 1 610 € – P75 1 980 €; 628 offres avec salaire) |
| Secteurs avec le plus d'offres | Commerce (343), Hôtellerie et restauration (315), Construction et métiers (226) |
| Paroisses avec le plus d'offres | Andorra la Vella (681), Escaldes-Engordany (146), Encamp (131) |
<!-- stats:end -->

## Fichiers

| Fichier | Contenu |
|---|---|
| [`data/latest.json`](data/latest.json) | Instantané complet : totaux, quartiles de salaire et répartition par secteur, paroisse, type de contrat, langue requise et source |
| [`data/by-sector.csv`](data/by-sector.csv) | Offres actives et salaire médian par secteur |
| [`data/by-parish.csv`](data/by-parish.csv) | Offres actives et salaire médian par paroisse (les 7 paroisses) |
| [`data/history.csv`](data/history.csv) | Une ligne par jour : offres actives, nouvelles offres, salaire médian et quartiles |

Pour les offres une par une, utilisez les flux de feinandorra.com : [`ofertes.json`](https://feinandorra.com/dades/ofertes.json), [`ofertes.csv`](https://feinandorra.com/dades/ofertes.csv), [RSS](https://feinandorra.com/ofertes/feed.xml).

## Méthode

- **Mise à jour** quotidienne par une GitHub Action ([`scripts/update.py`](scripts/update.py), bibliothèque standard de Python uniquement).
- **Offre active** : publiée en ce moment sur feinandorra.com. Les offres clôturées, retirées ou expirées sont supprimées à la source ; les doublons entre sources sont fusionnés.
- **Salaire** : brut mensuel en euros, uniquement pour les offres qui l'indiquent (les salaires annuels sont divisés par 12). La médiane et les quartiles portent uniquement sur ces offres.
- **Nouvelles ces 7 derniers jours** : offres dont la date de publication se situe dans les 7 jours précédant la mise à jour.
- Méthode complète : [feinandorra.com/fr/dades](https://feinandorra.com/fr/dades/#metodologia).

## Licence et citation

Données : [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.fr). Code : [MIT](LICENSE). Merci de citer **FeinAndorra (feinandorra.com)**, par exemple :

> Source : FeinAndorra, *Données du marché du travail en Andorre*, feinandorra.com, consulté le AAAA-MM-JJ.

## À propos

[feinandorra.com](https://feinandorra.com/fr/) est un moteur de recherche d'emploi gratuit pour l'Andorre, en catalan, espagnol et français, édité par BeNexe S.L. (Andorra la Vella). Contact : hola@feinandorra.com.
