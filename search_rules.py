"""Reproduce Clawdecade's three search crawler counts for 2026-12-26 offline."""
import argparse
import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

DATE = "2026-12-26"
FILE = Path(__file__).resolve().parent / "data" / f"ai-search-crawler-rules-{DATE}.csv"
NEWS = "News, Media & Publishing"
OAI, CLAUDE, PERPLEXITY = BOTS = ("OAI-SearchBot", "Claude-SearchBot", "PerplexityBot")
FIELDS = ["domain", "sector", "snapshot_date", "robots_observed", "evidence"]
FIELDS += [key for bot in BOTS for key in (bot, bot + "_group")] + ["report_url"]
OBSERVATIONS = {DATE: "same_day", "2026-12-12": "earlier", "2026-12-11": "earlier", "": "unknown"}
SHA256 = "7e4fa7be34db644b3ba312462a47704a403ba632c1d6e829f409f23ca02e98a2"


def read_snapshot():
    with FILE.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, strict=True)
        if sorted(reader.fieldnames or []) != sorted(FIELDS):
            raise ValueError("Unexpected search crawler CSV header")
        rows = list(reader)
    if len(rows) != 500 or len({r["domain"] for r in rows}) != 500:
        raise ValueError("Expected 500 distinct domains")
    for r in rows:
        domain = r["domain"]
        if None in r or None in r.values() or not domain or not r["sector"]:
            raise ValueError(f"Incomplete or extra fields for {domain}")
        if r["report_url"] != f"https://clawdecade.com/check/{domain}/":
            raise ValueError(f"Wrong report URL for {domain}")
        if r["snapshot_date"] != DATE or OBSERVATIONS.get(r["robots_observed"]) != r["evidence"]:
            raise ValueError(f"Inconsistent dates or evidence for {domain}")
        for bot in BOTS:
            rule, group = r[bot], r[bot + "_group"].lower()
            if r["evidence"] == "unknown":
                valid = rule == "unknown" and group == ""
            elif group == "(implicit)":
                valid = rule == "allow"
            else:
                valid = rule in ("allow", "block") and group in ("*", bot.lower())
            if not valid:
                raise ValueError(f"Invalid {bot} rule or group for {domain}")
    rows.sort(key=lambda r: r["domain"])
    canonical = json.dumps(rows, sort_keys=True, separators=(",", ":")).encode()
    if hashlib.sha256(canonical).hexdigest() != SHA256:
        raise ValueError(f"Values differ from the archived {DATE} observations")
    return rows


def mixed(row):
    return row[OAI] != row[CLAUDE] or row[OAI] != row[PERPLEXITY]


def summarize(label, rows):
    counts = Counter(r["evidence"] for r in rows)
    today = [r for r in rows if r["evidence"] == "same_day"]
    totals = Counter(r[OAI] for r in today)
    splits = Counter(r[OAI] for r in today if mixed(r))
    ratios = [f"{splits[k]}/{totals[k]}" if totals[k] else "n/a" for k in ("allow", "block")]
    print(f"{label:30} {len(today):8} {counts['earlier']:7} {counts['unknown']:7}"
          f" {sum(splits.values()):5} {ratios[0]:>10} {ratios[1]:>10}")
    return sum(splits.values()), len(rows) - len(today), len(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--news", action="store_true",
                        help="export CSV for news sites that blocked OAI-SearchBot but allowed another search bot")
    args = parser.parse_args()
    rows = read_snapshot()
    if args.news:
        fields = ["domain", CLAUDE, PERPLEXITY, "robots_observed", "report_url"]
        out = csv.DictWriter(sys.stdout, fields, extrasaction="ignore", lineterminator="\n")
        out.writeheader()
        out.writerows(r for r in rows if r["sector"] == NEWS and r["evidence"] == "same_day"
                      and r[OAI] == "block" and mixed(r))
        return
    print(f"Mixed means robots.txt allowed one search bot and blocked another at the root path on {DATE}.")
    print("OAI columns show mixed / total for each same-day OAI-SearchBot decision. A missing denominator appears as n/a.")
    print(f"{'Sector':30} Same day Earlier Unknown Mixed  OAI allow  OAI block")
    summarize("All sectors", rows)
    by_sector = {s: summarize(s, [r for r in rows if r["sector"] == s])
                 for s in sorted({r["sector"] for r in rows})}
    news, _, news_total = by_sector[NEWS]
    other, unresolved, other_total = summarize("All except news", [r for r in rows if r["sector"] != NEWS])
    gap = news / news_total - (other + unresolved) / other_total
    print("For the minimum gap, classify all unresolved sites outside news as mixed and none inside news.")
    print(f"{news}/{news_total} minus {other + unresolved}/{other_total} = {100 * gap:.1f} percentage points.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, csv.Error, ValueError) as error:
        sys.exit(str(error))
