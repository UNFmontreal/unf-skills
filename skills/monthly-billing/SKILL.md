---
name: monthly-billing
description: Produce and follow up the UNF's monthly MRI invoices. Use when UNF staff need to run the month-end billing (export and clean the LimeSurvey operator logbook, generate the PDF invoices with the unf_billing scripts), add a new PI, project or study to the billing database, apply a rate or agreement (pilot hours, adjusted rate, operator credit), explain a charge or a cancellation fee to a researcher, issue a corrected invoice, or chase an unpaid invoice.
---

# UNF monthly billing

MRI time is billed **monthly, per study**, from the **operator logbook** (a LimeSurvey form linked to each LibreBooking booking). The private repo `UNFmontreal/unf_billing` turns the logbook into one PDF invoice per study. The UNF coordinator emails the invoices to PIs. Payments go to the CIUSSS through the CRIUGM finance office.

Booking rules, cancellations, no-shows and how operators fill the logbook are covered in the **calendar-booking** skill. Billing is only as good as the logbook, so fix logbook entries there first.

| What | Where |
|---|---|
| Public rates and cancellation policy (EN/FR) | https://unf-montreal.ca/en/rate |
| Billing scripts (private) | https://github.com/UNFmontreal/unf_billing |
| Logbook source | LimeSurvey "logbook" survey, read through the RemoteControl JSON-RPC API |
| Study ↔ session-name mapping | https://github.com/UNFmontreal/bids_configs/blob/master/studies.json (downloaded by the scripts) |
| Billing database | local SQLite file `unf_billing.db` on the billing machine (git-ignored) |
| Generated invoices | `factures/<fiscal year>/<month>/` on the billing machine (git-ignored) |
| Sending mailbox | UNF admin mailbox (address in the internal UNF policies) |
| Payment receiver | CRIUGM finance office (payroll, grants and billing agent), CIUSSS du Centre-Sud-de-l'Île-de-Montréal |
| Operator procedures | "Logbook and booking documentation" (UNF Drive) |

## Rates (public, for projects started since June 2022)

| Category | Regular hours (Mon–Fri 9:00–17:00) | After 17:00 and weekends |
|---|---|---|
| UNF member (project done fully or partly at the UNF) | 550 $/h | 600 $/h |
| Private sector (negotiated with the Scientific Director, formal agreement) | 850 $/h + 30 % indirect costs | 900 $/h + 30 % indirect costs |

- Projects started before June 2022 keep their former rate. The real rate for each study is stored in the billing DB, not hard-coded.
- After 20:00 and on weekends: **minimum 3 h block**.
- If a team member is trained and authorized by the UNF to run the scanner, the **regular** rate applies off-hours.
- Any special rate or agreement must be approved by the **Scientific Director**.

## Billing rules (how the logbook becomes charges)

1. **Billable time = logbook start → end**, as validated during the cleaning step. Overruns are billed in **15-min increments**.
2. **Regular vs. off-hours split** (script logic): weekend sessions are all off-hours; on weekdays, time **before 9:00** is off-hours; a session that **runs past 17:00** is *not* surcharged for the part after 17:00; a session entirely outside 9–17 is all off-hours.
3. **Cancellations** (invoice footnotes):
   - (1) Deleted < 7 days ahead, slot not reused: **billed in full**.
   - (2) Deleted < 7 days ahead, slot **partly** reused by another team: unused part billed.
   - (3) No-show (participant or team): billed.
   - (5) Deleted ≥ 7 days ahead: free, up to **2 per study per week** (ISO week). The **3rd and later** are billed at full rate. The logbook flags these with `condition:morethan7days` in the comments.
4. **Delays**: (4) session extended because of the team or participant → extra time billed. A delay caused by the UNF → the originally booked total is billed, not more.
5. **Pilot**: new projects get **1–3 h free** (no participants, data not kept). Remaining pilot hours are tracked per study and applied as a discount until used up. More pilot time needs the Scientific Director's approval.
6. **UNF technical issue** that prevents scanning: not billed (the booking is flagged in LibreBooking, no logbook entry).
7. **Agreements ("ententes")** stored per study and printed on the invoice: free hours per month, adjusted hourly rate, tiered rate (one rate up to N hours, another after), maximum 2 h billed per night at the off-hours rate, and a credit when the team supplies its own MRI operator (including hours "banked" from operating for other studies). A "free hours per week" field exists but is **not implemented** (no discount applied).
8. **Payment terms** (printed on every invoice): due in **30 days**. A reminder is sent the following month. Unpaid after **60 days** → the group's **booking rights are suspended**. Payment by cheque to "CIUSSS CSMTL-IUGM", sent to the CRIUGM finance office. Payers who need direct-deposit details get them from that office.

## Common admin tasks

### Run the month-end billing

Prerequisites (one-time): Python env with the package installed (`pip install -e .`) and LaTeX (`latexmk`, `texlive-latex-recommended`, `texlive-pictures`, `texlive-latex-extra`). On the billing machine the env is `~/.venvs/billing`.

1. **Check the logbook is complete** for the month: every booking has an entry, delays and early starts are commented, and the RA is filled in (see calendar-booking).
2. **Extract and clean** the logbook (interactive):
   ```bash
   source ~/.venvs/billing/bin/activate
   extract_and_clean_log.py 2025-01-01 2025-01-31 billing_202501.csv
   ```
   - It asks for the LimeSurvey API password, unless `LIMESURVEY_PASSWORD` is set. `LIMESURVEY_URL`, `LIMESURVEY_USER` and `LIMESURVEY_SURVEY_ID` override the defaults.
   - It walks through the month **day by day**. For each day: pick which **duplicate** entry to keep (same booking token). Match each **deleted** booking against bookings that took its slot (perfect fit / potential fit / no fit) and keep, drop or edit times. Times are `HH:MM:SS`, and a changed duration marks the booking "partially used". Review **delayed** sessions (cause: UNF / Team / Other). Then validate the day.
   - It writes `tmp_save_billing_period_…_until_<day>.csv` after each day and the raw export `orig_db_billing_period_….csv`. Use `-f` to overwrite an existing output.
3. **List the studies** found in the cleaned file and check each one exists in the DB:
   ```bash
   create_billing.py billing_202501.csv 2024 01 --list_studies
   ```
   Session names containing `dev` or `pilot` prompt for the real study. Answers are saved in `manual_mapping.csv`, so you are not asked again.
4. **Dry run, then real run:**
   ```bash
   create_billing.py billing_202501.csv 2024 01 --no_effect_db   # dry run: DB not updated
   create_billing.py billing_202501.csv 2024 01                  # updates DB (a dated copy of unf_billing.db is made first)
   ```
   - Careful: **without** `--no_effect_db` the DB **is** updated (cumulative hours, pilot hours, operator bank, new invoice number).
   - `--study A B` / `--except_study C` limit the run. `--discount <amount>` applies a one-off discount when a single study is selected. `-v` gives verbose logs.
   - Invoice number = `IRM<fiscal year>-<next billing_id>`. The year argument appears to be the **fiscal year start** (Feb 2025 scans → `IRM24-…`).
   - Output: `factures/<year>/<month>/IRM<year>-<id>_<PI>_<study>_<month>.pdf`, in French, with a session table (date, status, operator, start, end, regular/off-hours time, cumulative hours, amount), agreements, totals, payment terms and footnotes.
5. **Review every PDF**: statuses and footnotes, off-hours split, pilot or agreement discounts, PI address block.
6. **Send** each invoice from the UNF admin mailbox, early in the following month:
   - Subject: `Facturation UNF - <Mois Année>` (e.g. `Facturation UNF - Février 2025`)
   - Body (FR): « Bonjour [PI], Voici la facture IRM [no] pour les scans du mois de [mois année]. Bonne journée, »
   - Attach the PDF. PIs usually forward it to their own university's finance office for payment, often copying the UNF admin mailbox.
7. **Record** each invoice in the invoice/payment register (see Open questions).

### Add a new PI, project or study to the billing DB

The study key must match an entry in `bids_configs/studies.json` (see calendar-booking, "Register a new study").

```bash
query_db.py list STUDIES
query_db.py create PIS data/pis/pi_<name>.json      # pi_gid, names, email, affiliation, billing address
query_db.py create PROJECTS project.json            # pi_gid, title, ethics number (key)
query_db.py create STUDIES study.json               # see fields below
query_db.py edit STUDIES study.json                 # change a rate or agreement
```

`STUDIES` fields include: `study_key`, `ethic`, `rate_onhour_before_limit`, `rate_onhour_after_limit`, `rate_offhour`, `number_scan_limit`, `hour_pilot_scan_left` / `_used`, `free_hour_per_month`, `free_hour_per_week`, `max_hour_per_night`, `mri_operator`, `bank_from_mri_operator`, `number_hours_onhour` / `_offhour` (running totals). `MRI_OPERATORS` lists team operators and their primary study. Example SQL inserts (`add_PI.sql`, `add_project.sql`, `add_study.sql`) are in the repo.

Non-standard billing address (e.g. an external hospital's accounting service): add it to the PI record. `headers.txt` holds a few special address blocks.

### Issue a corrected invoice

1. Fix the cause: logbook entry, cleaned CSV or DB value. If the DB was already updated, correct the running totals (`number_hours_*`, pilot hours, operator bank) with `query_db.py edit`.
2. Regenerate for that study only (`--study <key>`). Re-use the **same invoice number** and add `_correction` to the file name. The script assigns a new `billing_id`, so the number may need fixing by hand (see Open questions).
3. Email it with subject `Facturation UNF - Correction`, saying it replaces invoice IRM [no]. Payers must pay the **corrected** one.

### Follow up an unpaid invoice

1. Check the invoice/payment register monthly. Anything over 30 days gets a reminder email, subject `Facturation UNF - Retard`, naming the invoice number, its date and the scan month, and asking for proof of payment if it was already paid.
2. Over 60 days: tell the Scientific Director. The policy is to suspend the group's booking rights (block their bookings in LibreBooking).
3. Confirm payments with the CRIUGM finance office, which receives the cheques and deposits.

### Answer "why was I billed for this?"

Find the line's footnote number on the invoice and explain it using the billing rules above: (1) late cancellation, (2) partly reused slot, (3) no-show, (4) team-caused extension, (5) 3rd+ early cancellation in the same week. Disputes about policy go to the Scientific Director.

## Open questions (to confirm with the UNF team)

- [ ] Who runs the billing today, on which machine, and where are `unf_billing.db`, `manual_mapping.csv` and the `factures/` archive backed up?
- [ ] Where is the invoice/payment register kept (spreadsheet name/location), and who updates it when a payment comes in?
- [ ] Is the fiscal-year argument always the April-start fiscal year? How is a corrected invoice numbered (same number by hand, or new number)?
- [ ] Which admin mailbox address is current (two spellings are in use), and who has access to it?
- [ ] Are payments still by cheque only, or also by direct deposit or inter-institution transfer? Which CRIUGM finance contact handles UNF receipts today?
- [ ] Is the "non-member" category in the internal 2022–23 rate revision (between member and private rates) still used? It isn't on the website.
- [ ] Is a 60-day suspension ever actually applied, and who blocks the bookings?
- [ ] Should the "free hours per week" agreement be implemented, or is it obsolete?
- [ ] Does the script enforce the 3-h minimum after 20:00, or must it be fixed by hand during cleaning?
- [ ] Off-hours split: is not surcharging the part after 17:00 deliberate policy? The public page says after-17:00 time is billed at the higher rate.
- [ ] Are the testing room and the mock scanner billed? Through which process?

## Sources

`UNFmontreal/unf_billing` (README, `doc/readme.md`, `scripts/extract_and_clean_log.py`, `scripts/create_billing.py`, `scripts/query_db.py`, `unf_billing/utils/utils.py`, LaTeX invoice template); UNF website rates page (EN/FR, `UNFmontreal/unf-montreal.ca`); UNF Drive: "Logbook and booking_documentation.pdf", "Taux horaire - révision 2022-2023", "IMAGINE booking/screening/billing infra"; UNF admin emails "Facturation UNF - <mois>", "Facturation UNF - Correction", "Facturation UNF - Retard", "Information requise pour paiement de factures UNF".
