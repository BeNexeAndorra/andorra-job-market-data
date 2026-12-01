#!/usr/bin/env python3
"""Builds the aggregated Andorra job-market dataset from feinandorra.com open data.

Source: https://feinandorra.com/dades/ofertes.json (CC BY 4.0, FeinAndorra).
Output: data/latest.json, data/by-sector.csv, data/by-parish.csv, data/history.csv
and the figures block between <!-- stats:start --> and <!-- stats:end --> in every README.
Standard library only.
"""
from __future__ import annotations

import csv
import json
import math
import urllib.request
from collections import Counter, defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

SOURCE = "https://feinandorra.com/dades/ofertes.json"
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
UA = "andorra-job-market-data/1.0 (+https://github.com/BeNexe-Marcel/andorra-job-market-data)"

EMPLOYMENT = {"FULL_TIME": "full_time", "PART_TIME": "part_time", "SEASONAL": "seasonal",
              "TEMPORARY": "temporary", "CONTRACTOR": "contractor", "INTERN": "intern"}


def fetch() -> dict:
    req = urllib.request.Request(SOURCE, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def valid_salaries(jobs: list[dict]) -> list[float]:
    """Same rule as feinandorra.com: monthly gross between 300 € and 20,000 €."""
    return sorted(v for j in jobs if (v := j.get("salary_month_eur")) and 300 < v < 20000)


def quartiles(values: list[float]) -> dict:
    """Nearest-rank percentiles rounded to 10 €, as published on feinandorra.com/dades."""
    v = sorted(values)
    q = lambda p: int(math.floor(v[min(len(v) - 1, int(len(v) * p))] / 10 + 0.5) * 10)  # half-up, like JS Math.round
    if len(v) < 3:
        return {"n": len(v), "p25": None, "median": None, "p75": None}
    return {"n": len(v), "p25": q(0.25), "median": q(0.5), "p75": q(0.75)}


def build(src: dict) -> dict:
    jobs = src["jobs"]
    now = datetime.now(timezone.utc)
    week_ago = now - timedelta(days=7)

    def posted(j):
        try:
            return datetime.fromisoformat(j["posted_at"].replace("Z", "+00:00"))
        except (KeyError, TypeError, ValueError, AttributeError):
            return None

    salaries = valid_salaries(jobs)
    on_site = [j for j in jobs if not j.get("remote")]

    return {
        "date": src.get("updated") or now.date().isoformat(),
        "generated_at": now.replace(microsecond=0).isoformat(),
        "source": "https://feinandorra.com/dades/",
        "license": "CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/)",
        "attribution": "FeinAndorra (feinandorra.com)",
        "active_jobs": len(jobs),
        "new_last_7_days": sum(1 for j in jobs if (p := posted(j)) and p >= week_ago),
        "sources": len({j.get("source") for j in jobs if j.get("source")}),
        "remote_jobs": sum(1 for j in jobs if j.get("remote")),
        "salary_month_eur": quartiles(salaries),
        "by_sector": _grouped(jobs, "sector", "sector_name"),
        "by_parish": _grouped(on_site, "parish", "parish_name"),
        "by_employment_type": dict(Counter(EMPLOYMENT.get(j.get("employment_type"), "other") for j in jobs).most_common()),
        "by_language_required": dict(Counter(l for j in jobs for l in (j.get("languages") or [])).most_common()),
        "by_source": dict(Counter(j.get("source") or "other" for j in jobs).most_common()),
    }


def _grouped(jobs: list[dict], key: str, name: str) -> list[dict]:
    names, members, count = {}, defaultdict(list), Counter()
    for j in jobs:
        k = j.get(key)
        if not k:
            continue
        count[k] += 1
        names[k] = j.get(name) or k
        members[k].append(j)
    sal = {k: valid_salaries(js) for k, js in members.items()}
    return [{"id": k, "name": names[k], "jobs": n, "median_salary_eur": quartiles(sal[k])["median"],
             "jobs_with_salary": len(sal[k])} for k, n in count.most_common()]


def write(stats: dict) -> None:
    DATA.mkdir(exist_ok=True)
    (DATA / "latest.json").write_text(json.dumps(stats, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for fname, rows in (("by-sector.csv", stats["by_sector"]), ("by-parish.csv", stats["by_parish"])):
        with open(DATA / fname, "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["date", "id", "name", "jobs", "jobs_with_salary", "median_salary_eur"])
            for r in rows:
                w.writerow([stats["date"], r["id"], r["name"], r["jobs"], r["jobs_with_salary"], r["median_salary_eur"] or ""])

    hist = DATA / "history.csv"
    header = ["date", "active_jobs", "new_last_7_days", "jobs_with_salary", "median_salary_eur", "p25_salary_eur", "p75_salary_eur"]
    rows = []
    if hist.exists():
        with open(hist, encoding="utf-8") as f:
            rows = [r for r in csv.DictReader(f) if r["date"] != stats["date"]]
    s = stats["salary_month_eur"]
    rows.append({"date": stats["date"], "active_jobs": stats["active_jobs"], "new_last_7_days": stats["new_last_7_days"],
                 "jobs_with_salary": s["n"], "median_salary_eur": s["median"] or "",
                 "p25_salary_eur": s["p25"] or "", "p75_salary_eur": s["p75"] or ""})
    rows.sort(key=lambda r: r["date"])
    with open(hist, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=header)
        w.writeheader()
        w.writerows(rows)


LABELS = {
    "README.md": ("Date", "Active job offers", "New in the last 7 days", "Median gross monthly salary (published)",
                  "Top sectors", "Top parishes", "offers with salary"),
    "README.ca.md": ("Data", "Ofertes de feina actives", "Noves els últims 7 dies", "Sou brut mensual medià (publicat)",
                     "Sectors amb més ofertes", "Parròquies amb més ofertes", "ofertes amb sou"),
    "README.es.md": ("Fecha", "Ofertas de empleo activas", "Nuevas en los últimos 7 días", "Salario bruto mensual mediano (publicado)",
                     "Sectores con más ofertas", "Parroquias con más ofertas", "ofertas con salario"),
    "README.fr.md": ("Date", "Offres d'emploi actives", "Nouvelles ces 7 derniers jours", "Salaire brut mensuel médian (publié)",
                     "Secteurs avec le plus d'offres", "Paroisses avec le plus d'offres", "offres avec salaire"),
}


SECTORS = {  # id: (en, ca, es, fr)
    "hostaleria": ("Hospitality and catering", "Hostaleria i restauració", "Hostelería y restauración", "Hôtellerie et restauration"),
    "comerc": ("Retail", "Comerç", "Comercio", "Commerce"),
    "esqui-i-muntanya": ("Ski and mountain", "Esquí i muntanya", "Esquí y montaña", "Ski et montagne"),
    "construccio": ("Construction and trades", "Construcció i oficis", "Construcción y oficios", "Construction et métiers"),
    "salut": ("Health and care", "Salut i atenció", "Salud y atención", "Santé et soins"),
    "oficina": ("Administration and office", "Administració i oficina", "Administración y oficina", "Administration et bureau"),
    "banca": ("Banking and finance", "Banca i finances", "Banca y finanzas", "Banque et finance"),
    "tecnologia": ("Technology and marketing", "Tecnologia i màrqueting", "Tecnología y marketing", "Technologie et marketing"),
    "transport": ("Transport and logistics", "Transport i logística", "Transporte y logística", "Transport et logistique"),
    "neteja": ("Cleaning and maintenance", "Neteja i manteniment", "Limpieza y mantenimiento", "Nettoyage et entretien"),
    "educacio": ("Education and leisure", "Educació i lleure", "Educación y ocio", "Éducation et loisirs"),
    "benestar": ("Beauty and wellness", "Estètica i benestar", "Estética y bienestar", "Esthétique et bien-être"),
    "remot": ("Remote work", "Feina remota", "Trabajo remoto", "Télétravail"),
}
README_LANG = {"README.md": 0, "README.ca.md": 1, "README.es.md": 2, "README.fr.md": 3}


def fmt(n) -> str:
    return f"{n:,}".replace(",", " ") if isinstance(n, int) else "—"


def update_readmes(stats: dict) -> None:
    s = stats["salary_month_eur"]
    for fname, L in LABELS.items():
        i = README_LANG[fname]
        top = lambda rows, tr=False: ", ".join(
            f"{SECTORS[r['id']][i] if tr and r['id'] in SECTORS else r['name']} ({r['jobs']})" for r in rows[:3])
        p = ROOT / fname
        if not p.exists():
            continue
        salary = f"{fmt(s['median'])} € (P25 {fmt(s['p25'])} € – P75 {fmt(s['p75'])} €; {fmt(s['n'])} {L[6]})"
        block = "\n".join([
            "<!-- stats:start -->",
            "| | |", "|---|---|",
            f"| {L[0]} | {stats['date']} |",
            f"| {L[1]} | {fmt(stats['active_jobs'])} |",
            f"| {L[2]} | {fmt(stats['new_last_7_days'])} |",
            f"| {L[3]} | {salary} |",
            f"| {L[4]} | {top(stats['by_sector'], True)} |",
            f"| {L[5]} | {top(stats['by_parish'])} |",
            "<!-- stats:end -->",
        ])
        text = p.read_text(encoding="utf-8")
        a, b = text.find("<!-- stats:start -->"), text.find("<!-- stats:end -->")
        if a != -1 and b != -1:
            text = text[:a] + block + text[b + len("<!-- stats:end -->"):]
            p.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    data = build(fetch())
    write(data)
    update_readmes(data)
    print(f"{data['date']}: {data['active_jobs']} active jobs, median {data['salary_month_eur']['median']} €")
