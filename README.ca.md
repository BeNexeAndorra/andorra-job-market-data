# Dades del mercat laboral d'Andorra

[English](README.md) · **Català** · [Español](README.es.md) · [Français](README.fr.md)

Estadístiques obertes i actualitzades cada dia sobre les ofertes de feina a Andorra: quantes n'hi ha d'actives, en quins sectors i parròquies, i quins sous es publiquen. Es generen a partir de les dades obertes de [feinandorra.com](https://feinandorra.com), el cercador de feina d'Andorra, que reuneix sense duplicats les ofertes d'empreses, del Servei d'Ocupació, de les administracions, del BOPA i dels portals locals.

## Últimes xifres

<!-- stats:start -->
| | |
|---|---|
| Data | 2026-12-07 |
| Ofertes de feina actives | 1 294 |
| Noves els últims 7 dies | 163 |
| Sou brut mensual medià (publicat) | 1 710 € (P25 1 600 € – P75 1 980 €; 627 ofertes amb sou) |
| Sectors amb més ofertes | Comerç (340), Hostaleria i restauració (310), Construcció i oficis (232) |
| Parròquies amb més ofertes | Andorra la Vella (698), Escaldes-Engordany (146), Encamp (122) |
<!-- stats:end -->

## Fitxers

| Fitxer | Contingut |
|---|---|
| [`data/latest.json`](data/latest.json) | Fotografia completa: totals, quartils de sou i desglossament per sector, parròquia, tipus de contracte, idioma requerit i font |
| [`data/by-sector.csv`](data/by-sector.csv) | Ofertes actives i sou medià per sector |
| [`data/by-parish.csv`](data/by-parish.csv) | Ofertes actives i sou medià per parròquia (les 7 parròquies) |
| [`data/history.csv`](data/history.csv) | Una fila per dia: ofertes actives, ofertes noves, sou medià i quartils |

Per a les ofertes una a una, fes servir els fluxos de feinandorra.com: [`ofertes.json`](https://feinandorra.com/dades/ofertes.json), [`ofertes.csv`](https://feinandorra.com/dades/ofertes.csv), [RSS](https://feinandorra.com/ofertes/feed.xml).

## Metodologia

- **Actualització** diària amb una GitHub Action ([`scripts/update.py`](scripts/update.py), només biblioteca estàndard de Python).
- **Oferta activa**: publicada ara mateix a feinandorra.com. Les tancades, retirades i caducades es treuen a l'origen; les duplicades entre fonts s'unifiquen.
- **Sou**: brut mensual en euros, només de les ofertes que el publiquen (els sous anuals es divideixen per 12). La mediana i els quartils es calculen només sobre aquestes ofertes.
- **Noves els últims 7 dies**: ofertes amb data de publicació dins dels 7 dies anteriors a l'actualització.
- Metodologia completa: [feinandorra.com/dades](https://feinandorra.com/dades/#metodologia).

## Llicència i citació

Dades: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.ca). Codi: [MIT](LICENSE). Cal citar **FeinAndorra (feinandorra.com)**, per exemple:

> Font: FeinAndorra, *Dades del mercat laboral d'Andorra*, feinandorra.com, consultat el AAAA-MM-DD.

## Qui som

[feinandorra.com](https://feinandorra.com) és un cercador de feina gratuït per a Andorra, en català, castellà i francès, de BeNexe S.L. (Andorra la Vella). Contacte: hola@feinandorra.com.
