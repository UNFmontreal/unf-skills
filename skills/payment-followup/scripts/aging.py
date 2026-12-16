#!/usr/bin/env python3
"""Aging report and reminder drafts for UNF MRI invoices.

Reads a CSV export of the payment register (columns described in SKILL.md;
only open, partial and unverified invoices are considered),
prints overdue invoices per PI and writes one draft email per PI.
Drafts only: nothing is sent.

Usage:
    python aging.py register.csv [--today YYYY-MM-DD] [--out drafts/]
"""
import argparse
import csv
import datetime as dt
import os
import re
from collections import defaultdict

MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet",
        "août", "septembre", "octobre", "novembre", "décembre"]


def fr_date(d):
    return f"{'1er' if d.day == 1 else d.day} {MOIS[d.month - 1]} {d.year}"


def fr_month(ym):
    y, m = ym.split("-")[:2]
    return f"{MOIS[int(m) - 1].capitalize()} {y}"


def fr_amount(x):
    s = f"{x:,.2f}".replace(",", " ").replace(".", ",")
    return f"{s} $"


def bucket(days):
    if days <= 30:
        return "not due"
    if days <= 60:
        return "reminder"
    if days <= 90:
        return "second reminder"
    return "escalate"


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("register")
    ap.add_argument("--today", default=dt.date.today().isoformat())
    ap.add_argument("--out", default=None, help="folder for draft emails")
    args = ap.parse_args()
    today = dt.date.fromisoformat(args.today)

    per_pi = defaultdict(list)
    with open(args.register, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            status = row.get("status", "open").strip()
            if status not in ("open", "partial", "unverified"):
                continue
            if row.get("invoice_date", "").strip():
                inv_date = dt.date.fromisoformat(row["invoice_date"].strip())
            else:
                # Imported history has no invoice date: count from the month after the scans.
                y, m = (int(x) for x in row["scan_month"].strip().split("-")[:2])
                inv_date = dt.date(y + m // 12, m % 12 + 1, 1)
            amount = float(row["amount"].replace(",", "").replace("$", "").strip() or 0)
            if row.get("status") == "partial" and row.get("paid_amount"):
                amount -= float(row["paid_amount"].replace(",", ""))
            days = (today - inv_date).days
            n_rem = len([r for r in row.get("reminders", "").split(";") if r.strip()])
            per_pi[row["pi"]].append(dict(row, _date=inv_date, _amount=amount,
                                          _days=days, _bucket=bucket(days),
                                          _n_reminders=n_rem,
                                          _unverified=(status == "unverified")))

    order = ["escalate", "second reminder", "reminder", "not due"]
    for pi in sorted(per_pi):
        invs = sorted(per_pi[pi], key=lambda r: r["_date"])
        overdue = [r for r in invs if r["_bucket"] != "not due"]
        if not overdue:
            continue
        worst = min((r["_bucket"] for r in overdue), key=order.index)
        if any(r["_n_reminders"] >= 2 for r in overdue):
            worst = "escalate"
        total = sum(r["_amount"] for r in overdue)
        n_unv = sum(r["_unverified"] for r in overdue)
        flag = f"  ({n_unv} UNVERIFIED: confirm with finance before sending)" if n_unv else ""
        print(f"\n{pi}: {len(overdue)} overdue, {fr_amount(total)} -> {worst.upper()}{flag}")
        for r in overdue:
            print(f"  {r['invoice']:<14} {r['_date']}  {r['_days']:>4} d  "
                  f"{fr_amount(r['_amount']):>14}  reminders={r['_n_reminders']}"
                  + ("  UNVERIFIED" if r["_unverified"] else "")
                  + (f"  [{r['notes']}]" if r.get("notes") else ""))

        if args.out:
            os.makedirs(args.out, exist_ok=True)
            lines = [
                f"To: {overdue[0].get('to', '')}",
                f"Cc: {overdue[0].get('cc', '')}",
                "Subject: Facturation UNF - Factures impayées",
                f"Action: {worst}",
                *([f"VERIFY FIRST: {n_unv} invoice(s) have unverified status"] if n_unv else []),
                "",
                "Bonjour,",
                "",
                "Les factures indiquées au tableau ci-dessous n'ont toujours pas été payées"
                + (" : merci d'y donner suite le plus rapidement possible." if worst != "reminder" else " :"),
                "",
                "| Date de la facture | Période couverte | No facture | Montant |",
                "|---|---|---|---|",
            ]
            for r in overdue:
                lines.append(f"| {fr_date(r['_date'])} | {fr_month(r['scan_month'])} | "
                             f"{r['invoice']} | {fr_amount(r['_amount'])} |")
            lines += [f"| TOTAL | | | {fr_amount(total)} |", "",
                      "Si les paiements ont déjà été effectués, merci de nous transmettre "
                      "le numéro de confirmation afin que les services comptables puissent "
                      "les intégrer dans notre système.", "", "Cordialement,", ""]
            fname = re.sub(r"[^A-Za-z0-9_-]+", "_", pi).strip("_") + ".md"
            with open(os.path.join(args.out, fname), "w", encoding="utf-8") as f:
                f.write("\n".join(lines))


if __name__ == "__main__":
    main()
