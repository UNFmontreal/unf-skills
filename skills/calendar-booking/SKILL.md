---
name: calendar-booking
description: Manage the UNF MRI booking calendar (LibreBooking at reservation.unf-montreal.ca). Use when UNF staff need to review or approve bookings, enforce the booking rules (slot packing, opening hours, off-hours, buffers), handle cancellations, no-shows and delays, block time for maintenance or holidays, register a new study's session-name pattern, or answer a researcher's question about how to book the MRI, mock scanner or testing room.
---

# UNF calendar booking

The UNF books the MRI and its other rooms through a customized **LibreBooking** instance (a fork of Booked Scheduler), linked to **LimeSurvey** forms for participant screening and the operator logbook.

| What | Where |
|---|---|
| Booking calendar | https://reservation.unf-montreal.ca |
| Public user docs (EN/FR) | https://unf-montreal.ca/en/documentation/facility/reservation/ |
| Booking rules (public) | https://unf-montreal.ca/en/documentation/your_study/setup_mri/reservation/ |
| Rates and cancellation policy | https://unf-montreal.ca/en/rate |
| Study session-name patterns | https://github.com/UNFmontreal/bids_configs/blob/master/studies.json |
| LibreBooking source (UNF fork) | https://github.com/UNFmontreal/LibreBooking |
| Docker deployment | https://github.com/UNFmontreal/librebooking-docker |
| Automated sender (users must whitelist it) | `reservationunf@criugm.qc.ca` |
| Support address for users | `support.unf@criugm.qc.ca` |

Bookable resources: **MRI Prisma-fit 3T scanner**, **MRI scanner mock** (simulation room), **Testing Room (R0743)**. Peripheral equipment (coils, eye-tracker, etc.) is added to a booking as an accessory.

## Booking rules (what to enforce)

1. **Minimum 30 min**, then in **15-min increments**.
2. **Opening hours:** Monday to Friday, 9:00–12:00 and 13:00–17:00, excluding statutory holidays.
3. **Setup and clean-up** must fit inside the booked slot. A **15-min buffer** is kept between two research groups for post-scan disinfection.
4. **Pack bookings, don't fragment the day.** If a half-day (morning or afternoon) is empty, a new booking must **start at the beginning** (9:00 or 13:00) or **end at the end** (12:00 or 17:00). Never leave gaps that are too short for other groups (many need 1h30–2h). When the schedule gets busy, enforce this strictly.
5. **Off-hours** (after 17:00, weekends) only with **prior approval from the Scientific Director** and a formal agreement:
   - higher hourly rate (see the rates page);
   - a booking after 17:00 shorter than 3 h must **end at 20:00**;
   - after 20:00: **minimum 3 h**, or billed as 3 h;
   - if a research-team member is trained and authorized by the UNF to operate the scanner, the regular rate applies.
6. **One booking per participant.** Title = project name. Mandatory fields: title, **session name**, research assistant (RA). Tick **Phantom** for phantom scans.
7. **Session name** must match the study's regex in `studies.json`. Never use a participant's real name, on the calendar or on the console.

## Booking status colours

Yellow = pending, the screening isn't filled yet. Blue = screening submitted. Green = screening reviewed and validated by UNF staff. Users get a daily reminder email during the 12 days before the scan until the screening is filled.

## Common admin tasks

### Review incoming bookings

For each new or pending booking, check:
- the rules above, especially **packing (rule 4)**;
- off-hours bookings have the Scientific Director's approval;
- the session name follows the study pattern;
- there is a 15-min buffer from the previous group.

If a booking breaks the packing rule, ask the user to move it. Template (FR):

> Petit suivi sur ta réservation du [date] sur le calendrier IRM de l'UNF. Pour éviter de laisser des plages disjointes dans l'horaire, lorsqu'il n'y a pas d'autre réservation sur la demi-journée, merci de placer ta réservation pour commencer au début de la période (9h00 ou 13h00) ou finir à la fin (12h00 ou 17h00). Certains groupes ont besoin de 1h30 ou 2h, alors les trous plus courts deviennent inutilisables. Merci !

### Register a new study (session-name pattern)

A booking is rejected if its session name doesn't match a known study. To add a study, open a PR on `UNFmontreal/bids_configs`, adding an entry to `studies.json`:

```json
"<group>_<study>": {
  "regex": "^(?P<study>STUDY)_(?P<subject>[0-9]{3})$",
  "multisession": 0,
  "gid": <unix group id>,
  "gid_name": "<group>",
  "ethic": "<ethics approval number, e.g. CER_VN_25-26-14>"
}
```

The study needs a valid ethics approval number, and the group needs a UNF server account (see the accounts skill).

### Block time (maintenance, holidays, Siemens service, equipment issues)

Create a **blackout** on the affected resource in LibreBooking admin. Check that no existing booking conflicts. If one does, contact that team before saving.

### Handle cancellations, no-shows and incidents (operator side)

| Situation | In the booking system | In the logbook | Notify |
|---|---|---|---|
| Scan went as planned | nothing | fill as usual | — |
| Team cancels within 24 h (they can't delete it themselves) | open booking → write "Cancellation from the team" in the description → **Delete** (don't press Update) | none | post the freed slot in Slack `#unf-calendar` with `@channel` |
| Team says they're cancelling < 7 days ahead but didn't delete | same as above | none | email the team reminding them to delete it themselves |
| No-show (participant or team) | description "No show-participant" / "No show-research team" → **Delete** | none | post the freed slot in `#unf-calendar` |
| UNF technical issue prevents scanning | tick **UNF Technical issue (MRI/Operator)** → **Update** | none | post in `#unf-staff` |
| UNF issue delays the start | nothing | adjust the hours; tick "Retard dû à l'UNF" and comment; keep the originally booked total | post in `#unf-staff`; if the next team is affected beyond the 30-min buffer, notify them after approval |
| Participant withdraws during the scan | description "Participant withdrew" → **Delete** | — | post the freed slot in `#unf-calendar` |
| Team arrives early and starts early | nothing | comment, e.g. "Early start, booked 14h-15h, scanned 13h30-14h30" | post the freed slot in `#unf-calendar` |
| Team arrives late and finishes late (only if the next team isn't affected) | update the booking times | adjust hours; tick "Retard dû à l'équipe de recherche" | — |
| Logbook link missing | update the booking | — | if still missing, ask in `#support-unf` |
| Unsure | — | — | ask in `#support-unf` with `@channel` |

Logbook comments: short, about *this* booking only (never "see the other scan"). Always fill in the RA's name. Forward any cancellation or delay received in a personal mailbox to `support.unf@criugm.qc.ca`.

### Billing implications of cancellations (to explain to users)

- Cancelled **< 7 days** ahead: billed, unless another team takes the whole slot. If only part of it is taken, the rest is billed.
- Cancelled **> 7 days** ahead: free, up to **2 per week per project**. The 3rd and later ones that week are billed in full.
- Overruns are billed in 15-min increments.
- New projects get a free **pilot of 1–3 h** (no participants; the data isn't kept).

### Answer a researcher's "how do I book?" question

Point them to the public step-by-step page. In short:
1. Get an account by emailing `support.unf@criugm.qc.ca` (full name, email, phone, PI info).
2. Whitelist `reservationunf@criugm.qc.ca`.
3. Select the slot on the right resource and fill in the title, session name and RA.
4. Send the screening link to the participant as early as possible.
5. Delete via *More → Delete*. Check the cancellation policy first.

## Infrastructure (for IT)

- Docker stack: LibreBooking (UNF fork) + MariaDB + LimeSurvey (screening and logbook forms), behind a reverse proxy with Let's Encrypt certificates.
- UNF customizations: session-name validation per study, automatic screening and logbook LimeSurvey links with reminders, double screening for an accompanying caregiver, off-hours permissions, quotas and buffers, blackouts, per-booking peripheral equipment.
- Moving to a new server changes the screening links. Any link already sent to a participant stops working (this happened in Sept 2021).

## Open questions (to confirm with Basile)

- [ ] Which server/VM hosts the stack, and how is it deployed and updated (compose vs swarm, which repo/branch is live)?
- [ ] Where are the admin logins kept (password manager entry name)?
- [ ] Who can approve bookings in LibreBooking today, and which groups/permissions exist?
- [ ] Is approval still manual for all bookings, or automatic when rules pass?
- [ ] How are the opening-hours rules, buffers and quotas configured (schedule layout, quota settings)? Are they enforced by the system or by staff?
- [ ] Backup of the MariaDB and LimeSurvey databases: where, how often, how to restore?
- [ ] Which is the correct support address: `support.unf@criugm.qc.ca` (website) or `supportunf@criugm.qc.ca` (seen in emails)?
- [ ] How do billing scripts pull data from the calendar and logbook (`UNFmontreal/unf_billing`)?

## Sources

UNF website docs (`UNFmontreal/unf-montreal.ca`), "Rappels – Règles de réservation" and "Logbook and booking documentation" (UNF Drive), "UNF MRI booking / screening system" slides (2024), issue UNFmontreal/unf-skills#2.
