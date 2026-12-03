---
name: unf-accounts
description: Create, modify and deactivate UNF user accounts. Use when UNF staff need to onboard or offboard a researcher, student or research assistant; open a booking-calendar (LibreBooking) account; create a UNF server account or add someone to a lab's unix group so they can reach their MRI data; invite someone to the UNF Slack; issue or revoke a building access card; check the MRI safety training prerequisite; or answer a user's "how do I get an account?" question.
---

# UNF accounts

A new UNF user typically needs several separate accounts and permissions. Each one is requested by email to `support.unf@criugm.qc.ca`. The **booking account and the server account are different**, with different usernames and passwords. Tell users this, because it is a frequent source of confusion.

| What | Where |
|---|---|
| Public "get an account" page (EN/FR) | https://unf-montreal.ca/en/documentation/welcome/account/ |
| MRI safety training (public page + registration form) | https://unf-montreal.ca/en/course/safety_training/ |
| Safety training policy (public) | https://unf-montreal.ca/en/documentation/welcome/safety_guidelines/ |
| Access card (public) | https://unf-montreal.ca/en/documentation/your_study/visit/ |
| Data download instructions (needs a server account + group) | https://unf-montreal.ca/en/documentation/your_data/download_data/ |
| Booking calendar | https://reservation.unf-montreal.ca |
| UNF Slack | https://mic-unf.slack.com |
| Study → unix group mapping (`gid`, `gid_name`) | https://github.com/UNFmontreal/bids_configs/blob/master/studies.json |
| Account requests and support (users write here) | `support.unf@criugm.qc.ca` |
| Automated booking sender (users must whitelist it) | `reservationunf@criugm.qc.ca` |
| Internal rules: roles, training levels, cards and keys, data access | UNF policies, private repo `UNFmontreal/unf-policies` (working draft, staff only). Not copied here. |

## What each account gives

| Account / permission | Gives | Prerequisite | Who handles it |
|---|---|---|---|
| **Booking calendar** (LibreBooking) | Booking the MRI, mock scanner and testing room | Request email with the info below | UNF staff with LibreBooking admin rights |
| **UNF server account** (unix user, member of the lab's group) | Downloading MRI data, compute servers, `$HOME` and lab data space | Request email. Older docs say it is created in person at CRIUGM, with a short demo of data download | IT admin |
| **Lab unix group** | Read access to the lab's data under `/unf/dicoms/by_groups/<group>`, `/unf/bids/<group>` (BIDS conversion), `/unf/dicoms/by_groups_tar/<group>` (pre-2016) | Server account + the PI's agreement | IT admin |
| **Slack** (`mic-unf.slack.com`) | Q&A and help between users and staff; staff channels such as `#unf-calendar`, `#unf-staff`, `#support-unf` | Request (users are "encouraged" to ask) | Slack admin |
| **Access card** (smart card for the UNF doors) | Opens the main UNF entrance and the door from the waiting room to the preparation room | **MRI safety training completed**; **$20 deposit**; request to the MRI safety officer via `support.unf@criugm.qc.ca` | MRI safety officer |
| **Keys** | Restricted zones | See the UNF policies (private repo `UNFmontreal/unf-policies`, *Gestion des accès*) | MRI safety officer |

## Rules

1. **Safety training first.** MRI safety training (level 1, ~1 h, free, about once a month) is mandatory for anyone who will enter the UNF: researchers, students, postdocs, RAs, operators, technical staff. No access card before it is done. The participant-style screening form is part of the training. MRI staff screening is reviewed every year.
2. **Data is per lab.** Lab members can see all of their lab's data but must only touch the studies they're involved in. Anyone who notices access to another lab's data must report it right away, following the UNF policies (private repo `UNFmontreal/unf-policies`, Annexe A).
3. **Credentials are individual.** Logins and door codes must never be shared. Accounts can be **individual or team** accounts (website). Prefer individual accounts so they can be revoked one person at a time.
4. **New study → new group mapping.** A study's session names and unix group must be in `studies.json` (see the calendar-booking skill), and the group must exist on the servers.
5. Never put passwords in email threads, Slack, GitHub or this repo.

## Common admin tasks

### Handle a new account request

The user (or their PI) emails `support.unf@criugm.qc.ca`. Check the request has:
1. full name, address, daytime phone;
2. the email to use for booking confirmations;
3. the PI's full name, address and phone (if different);
4. which lab/group and which study they work on (needed for data access, e.g. "access to the platform and to data/<lab>").

Then:
- **Booking:** create the LibreBooking user with that email. Remind them to whitelist `reservationunf@criugm.qc.ca`.
- **Server:** create the unix user and add it to the lab's group (`gid_name` in `studies.json`). If the lab has no group yet, create it and add the study to `studies.json`. For how the password is delivered, see Open questions.
- **Slack:** invite them to `mic-unf.slack.com`.
- **Safety training / card:** if they'll come on site, point them to the training registration. Issue the card only after training and the $20 deposit.
- Reply on the same thread saying what was created. Check first whether the person already has an account (it happens: "X already had an account").

Reply template (FR):

> Bonjour, ton compte UNF est créé. Attention : le compte du calendrier de réservation et le compte serveur (téléchargement des données) sont distincts, avec des identifiants différents. Pense à ajouter reservationunf@criugm.qc.ca à tes expéditeurs approuvés. Pour accéder au site, il faut avoir suivi la formation sécurité IRM : https://unf-montreal.ca/fr/course/safety_training/

### Give an existing user access to another lab's / study's data

Only with the agreement of that study's PI. Add the user to the relevant unix group (`gid_name`). Log who approved it in the support thread.

### Onboarding checklist (new researcher / student / RA)

- [ ] MRI safety training booked/done (screening form on file)
- [ ] Booking calendar account
- [ ] Server account + lab group
- [ ] Slack invite
- [ ] Access card (after training + deposit)
- [ ] Study registered in `studies.json` if it's a new study (ethics number required)
- [ ] For staff/operators only: operator training and keys (per the UNF policies (private repo `UNFmontreal/unf-policies`)), staff Slack channels, `support.unf` mailbox access

### Offboarding checklist (person leaves the lab / UNF)

- [ ] Ask the PI what to do with the person's files (home folder and lab space) before deleting anything. Deleted files remain restorable from backup for one month only.
- [ ] Disable the server account (lock rather than delete first) and remove it from the lab group
- [ ] Deactivate the LibreBooking account. Reassign or cancel future bookings
- [ ] Deactivate or remove from Slack
- [ ] Revoke the access card, return the card and handle the deposit
- [ ] For staff: return keys, remove from `support.unf` mailbox/forwarding, rotate any shared credentials they knew

## Open questions (to confirm with Basile)

- [ ] Refresher training and card-revocation rules are in the UNF policies (private, not yet approved). Once approved, add a periodic cleanup task here that points to them.
- [ ] Where are user accounts managed today (an LDAP directory was used historically; is it still the case)? Exact commands/tooling to create a user, create a group, add to a group, lock an account.
- [ ] How are initial passwords delivered, and can users reset their own?
- [ ] Is the server account still created in person, or remotely now?
- [ ] Who has LibreBooking admin rights to create/deactivate users, and are user groups/permissions (e.g. off-hours) set per user?
- [ ] Who are the Slack workspace admins? Is there a policy on external guests and on deactivating users who left?
- [ ] Which mailing lists exist (users, operators, staff), who manages them, and how are people added/removed? The sources don't mention any.
- [ ] Access card: who programs the cards (UNF safety officer, CRIUGM or IUGM security?), how is the $20 deposit collected/refunded, and is there a list of active cards?
- [ ] Where is the list of trained staff (see the UNF policies, *Rôles et formation*) and the staff screening forms kept?
- [ ] Is there a disk quota per user/lab, and what happens to a lab's data when the PI leaves?
- [ ] Team accounts: still allowed, and how are they revoked when a member leaves?
- [ ] Which is the correct support address: `support.unf@criugm.qc.ca` (website) or `supportunf@criugm.qc.ca` (seen in emails)? Who has access to the mailbox?
- [ ] The website names an individual as the server-account contact; update it to the support address?

## Sources

UNF website (`UNFmontreal/unf-montreal.ca`: `welcome/account.md`, `welcome/safety_guidelines.md`, `course/safety_training.md`, `your_study/visit.md`, `facility/MRI.md`, `your_data/download_data.md`, `welcome/_index.md`), older docs (`UNFmontreal/unfdoc`: `01-arrive/1.2-accounts.md`, `05-data/5.1-servers.md`, `5.3-servers.md`), `UNFmontreal/bids_configs` `studies.json`, `UNFmontreal/unf_support` README and issue #3, "IT_management" (UNF Drive); internal rules are referenced in, not copied from, `UNFmontreal/unf-policies` (private), support email threads (account requests).
