# Andorra job market data

**English** · [Català](README.ca.md) · [Español](README.es.md) · [Français](README.fr.md)

Open, daily-updated statistics on job offers in Andorra: how many jobs are active, in which sectors and parishes, and what salaries are published. Built from the open data of [feinandorra.com](https://feinandorra.com), Andorra's job search engine, which gathers offers from companies, the Andorran Employment Service (Servei d'Ocupació), public administrations, the BOPA and local job portals, without duplicates.

## Latest figures

<!-- stats:start -->
| | |
|---|---|
| Date | 2026-12-08 |
| Active job offers | 1 293 |
| New in the last 7 days | 140 |
| Median gross monthly salary (published) | 1 710 € (P25 1 600 € – P75 1 980 €; 626 offers with salary) |
| Top sectors | Retail (339), Hospitality and catering (309), Construction and trades (232) |
| Top parishes | Andorra la Vella (698), Escaldes-Engordany (146), Encamp (121) |
<!-- stats:end -->

## Files

| File | Content |
|---|---|
| [`data/latest.json`](data/latest.json) | Full snapshot: totals, salary quartiles, breakdown by sector, parish, contract type, required language and source |
| [`data/by-sector.csv`](data/by-sector.csv) | Active offers and median salary per sector |
| [`data/by-parish.csv`](data/by-parish.csv) | Active offers and median salary per parish (the 7 parishes of Andorra) |
| [`data/history.csv`](data/history.csv) | One row per day: active offers, new offers, salary median and quartiles |

Need individual offers? Use the live feeds on feinandorra.com: [`ofertes.json`](https://feinandorra.com/dades/ofertes.json), [`ofertes.csv`](https://feinandorra.com/dades/ofertes.csv), [RSS](https://feinandorra.com/ofertes/feed.xml).

## Method

- **Updated** every day by a GitHub Action ([`scripts/update.py`](scripts/update.py), Python standard library only).
- **Active offer**: currently listed on feinandorra.com. Closed, withdrawn and expired offers are removed at source; duplicates published by several sources are merged.
- **Salary**: gross monthly salary in euros, only for offers that publish one (annual salaries are divided by 12). Medians and quartiles are calculated on those offers only.
- **New in the last 7 days**: offers whose publication date is within the 7 days before the update.
- Full methodology: [feinandorra.com/dades](https://feinandorra.com/dades/#metodologia).

## License and citation

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: [MIT](LICENSE). Please credit **FeinAndorra (feinandorra.com)**, for example:

> Source: FeinAndorra, *Andorra job market data*, feinandorra.com, accessed YYYY-MM-DD.

See also [`CITATION.cff`](CITATION.cff).

## About

[feinandorra.com](https://feinandorra.com) is a free job search engine for Andorra, in Catalan, Spanish and French, run by BeNexe S.L. (Andorra la Vella). Contact: hola@feinandorra.com.
