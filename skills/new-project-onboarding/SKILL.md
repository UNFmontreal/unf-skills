---
name: new-project-onboarding
description: Onboard a new research project at the UNF, from first contact to first participant. Use when UNF staff need to check a project's ethics approval (CÉR VN), organize the scientific review of an imaging protocol, get the team through MRI safety training, register the study code and session-name pattern, explain the pilot-hours and billing rules, set up the scan protocol and the study SOP, plan peripheral equipment, or give the team access to its data.
---

# UNF new project onboarding

A new MRI project goes through the same steps every time: ethics, safety training, accounts, protocol, study code, SOP, pilot, then the first participant. Most of the researcher-facing rules are on the public website. This skill is the staff-side checklist.

| What | Where |
|---|---|
| Ethics approval (public) | https://unf-montreal.ca/en/documentation/welcome/ethic/ |
| CÉR VN (Comité d'éthique de la recherche – Vieillissement et neuroimagerie) | https://ccsmtl-mission-universitaire.ca/fr/cer-vieillissement-et-neuroimagerie |
| Nagano (ethics submission platform, CCSMTL) | https://ccsmtl.nagano.ca/login |
| MRI safety training (registration) | https://unf-montreal.ca/en/course/safety_training/ |
| Safety training rules | https://unf-montreal.ca/en/documentation/welcome/safety_guidelines/ |
| User account request | https://unf-montreal.ca/en/documentation/welcome/account/ |
| Sequence parameters and project code | https://unf-montreal.ca/en/documentation/your_study/setup_mri/parameters/ |
| Stimuli and peripheral equipment | https://unf-montreal.ca/en/documentation/your_study/setup_mri/stimuli/ |
| Day-of-scan checklist, access card | https://unf-montreal.ca/en/documentation/your_study/visit/ |
| Rates, pilot and cancellation policy | https://unf-montreal.ca/en/rate |
| Data download | https://unf-montreal.ca/en/documentation/your_data/download_data/ |
| Study codes and session-name patterns | https://github.com/UNFmontreal/bids_configs/blob/master/studies.json |
| Per-study scanning SOPs (private) | https://github.com/UNFmontreal/UNF_SOP (`template/readme.md`, `generic/readme.md`) |
| Support address | `support.unf@criugm.qc.ca` |

## Rules (what to enforce)

1. **No ethics approval, no scanning.** A valid ethics approval is required before booking the MRI, scanning, or even recruiting. Imaging projects run at the UNF go to the **CÉR VN**, submitted through **Nagano**.
2. **The scanned sequences must be part of the protocol approved** by the scientific and ethics committees.
3. **MRI safety training is mandatory** for everyone who will enter the UNF (researchers, students, RAs, operators), **before** the project starts. It is free, takes about 1 h and runs about once a month. An access card requires the training plus a $20 deposit.
4. **Sequences and parameters go to UNF staff at least one week before the pilot**, so the protocol can be built in time.
5. **Pilot:** each new project gets **1 to 3 h free** to test and tune its protocol. **No study participants** in the pilot, and pilot data is **not kept** on UNF servers. More pilot time needs the **Scientific Director's** approval.
6. **Never use a participant's name**, on the calendar or on the console. Each project uses a project code plus a participant ID (e.g. `WMT_001`), and keeps the same pattern for the whole study.
7. **Rates depend on status.** UNF member (academic) rate, or private-sector rate (+30% indirect costs), which is negotiated with the Scientific Director under a signed formal agreement. Off-hours use needs the Scientific Director's approval (details in the calendar-booking skill).
8. **Outside equipment must be checked by UNF staff** before it enters the MRI room. Only MR-safe or MR-conditional equipment is allowed.
9. **The research team runs its own peripherals.** UNF staff run the scanner. The team sets up, tests and puts away the stimulus and recording equipment, and backs up its behavioural and physiological data.
10. **At least one research-team member must be present** at every session. If the participant is a team member (e.g. a pilot), a second team member must be there.

## Common admin tasks

### Onboarding checklist (first contact → first participant)

- [ ] **1. First contact.** The request comes to `support.unf@criugm.qc.ca`. Collect:
  - project title;
  - PI (responsible for the project and its costs) and affiliation;
  - experimenter (RA or student who will run the sessions);
  - ethics status: approved (number and date), under review, or not yet submitted;
  - intended use: acquisition, pilot or development;
  - equipment needed (audio, projector, response boxes, other);
  - billing status: UNF member or private sector.
- [ ] **2. Ethics.** Check the CÉR VN approval number, or point the team to Nagano. For imaging projects under CÉR VN review, the UNF coordinator organizes the scientific review (see below).
- [ ] **3. Safety training.** Register every team member who will come to the UNF. Keep a record of who completed it.
- [ ] **4. Accounts.** Each team member emails `support.unf@criugm.qc.ca` with their full name, email and phone, plus the PI's information. They whitelist `reservationunf@criugm.qc.ca` and may join the UNF Slack. Account creation and the project's server group are covered by the accounts skill.
- [ ] **5. Protocol design.** Set up a meeting between the team and the Scientific Director / MRI physicist (always cc support). Agree on:
  - the coil: 20-, 32- or 64-channel head coil, or spine, knee or flex coil;
  - the sequences, their order and their duration;
  - key parameters (TR/TE, FOV, slices, voxel size, acceleration).

  Start from the UNF default protocols. The MRI technologist or coordinator builds the protocol on the console. A protocol document listing the coil, sequences and parameters should be signed by the technologist and the researcher.
- [ ] **6. Study code and session-name pattern.** Agree on the project code and the session-name pattern, then register them in `studies.json` (see below).
- [ ] **7. Study SOP.** Create the study's SOP in `UNF_SOP` (see below).
- [ ] **8. Peripheral equipment.** Confirm what the team will use from the UNF equipment list:
  - stimulus PC with E-Prime 3, projector;
  - Biopac MP-160 physiological recording;
  - response boxes, fibre-optic microphone, TTL trigger simulator, MRI-compatible camera, eye-tracker.

  Laptops connect through the video switcher, which needs a VGA output or adapter. Have UNF staff check any outside equipment. Add the equipment to the booking as an accessory.
- [ ] **9. Pilot.** The team books the pilot slot (see the calendar-booking skill). Check that the protocol is ready and that no study participant is scanned. Have the MRI physicist or technologist review the images with the team. Fix the protocol and update the SOP.
- [ ] **10. Data access.** Check that the team's UNF accounts are in the study's group (`gid_name`), so they can download their DICOMs (public data-download page).
- [ ] **11. First participant.** The team books with a session name that matches the regex and sends the screening link early (see the calendar-booking skill). UNF staff review the screening. On the day, the team brings:
  - the signed screening form;
  - a copy of the consent form signed by the participant, the PI and the person running the study;
  - details of any surgery or implant, checked for 3T safety before the scan date.

  The day-of-scan steps are on the public visit page.

### Organize the scientific review for the CÉR VN

For an imaging project submitted to the CÉR VN, the UNF coordinator:
1. Finds two scientific reviewers with MRI expertise (UNF directors or experienced UNF researchers), with the Scientific Director in cc.
2. Sends each reviewer the protocol and the **CÉS-RNQ evaluation grid** (`CÉS-RNQ Grille d'évaluation`).
3. Collects the completed grids before the CÉR meeting deadline and forwards them to the committee.

Whether this review is still needed is an open question (issue #3, below).

### Register the study code (`bids_configs/studies.json`)

Open a PR on `UNFmontreal/bids_configs` adding one entry. The JSON template, and the rule that bookings are rejected when the session name doesn't match, are in the calendar-booking skill. Onboarding-specific points:
- `regex` uses named groups `study`, `subject` and, if present, `session`. Keep it strict: a fixed study code and a fixed number of digits, e.g. `^(?P<study>WMT)_(?P<subject>[0-9]{3})$`.
- `multisession`: `1` if the same participant has several sessions under one pattern, else `0`.
- `gid` / `gid_name`: the PI's Unix group on the UNF servers. It controls who can read the data. Reuse the existing group if the PI already has studies.
- `ethic`: the approval number, e.g. `CER_VN_YY-YY-NN`. Don't leave it empty.
- Optional: a BIDS conversion config at `<gid_name>/config_<STUDY>.json` (dcm2bids format, matching on `SeriesDescription` / `ProtocolName`). Name the console sequences consistently so this mapping is easy (e.g. `anat_T1w`, `bold_task-rest`).
- On the console, the operator puts the session name in **Last Name** and the group in **Referring physician** (see `generic/readme.md` in `UNF_SOP`).

### Create the study SOP (`UNF_SOP`)

1. Copy `template/readme.md` (and `img/`) to a new folder named after the study code.
2. Fill in:
   - **Study information**: title, PI, study ID (= booking code), ethics number, session length and scan time.
   - **Equipment required**: head coil, participant comfort, lighting/stimulus/response, monitoring, and what the researcher brings.
   - **Protocol location** on the console, plus a PDF printout of the protocol.
   - **List of sequences** with durations, with per-sequence notes: localizers, anatomical (with an FOV orientation image), diffusion, fMRI, spectroscopy.
   - **Post-scanning** instructions, e.g. copy raw data (TWIX), reset the stimulus equipment, wait for delayed reconstruction, QA checks.
3. Link the ethics approval and the internal emergency-contact document. Don't copy contacts or participant information into the repo.
4. Point operators to `generic/readme.md` for common procedures: registering a session, FOV positioning (e.g. AC-PC), advanced shimming, PMU recording, what to do if the scanner hangs.
5. Record each revision in the **Document history** table. Update the SOP after the pilot.

### Answer "can we start scanning?"

Yes only if all of these are true:
- the ethics approval is valid;
- the team has done the safety training and has accounts;
- the study is in `studies.json`;
- the protocol is on the console;
- the pilot is done.

If any item is missing, say which step is blocking and point to the public page for it.

## Open questions (to confirm with the UNF team)

- [ ] **Is the CÉS-RNQ scientific review still needed** (issue UNFmontreal/unf-skills#3)? The CÉS-RNQ was set up when the UNF was created, because the ethics committee of the time couldn't assess the imaging part, and the RNQ no longer exists. Can CÉR VN researcher members do the scientific review of UNF imaging projects instead? If the review stays, who coordinates it after the current coordinator leaves, and where is the up-to-date evaluation grid kept?
- [ ] **Pilot time:** the rates page says "1 to 3 h (maximum)", but the stimuli page says "a MINIMUM one free hour". Which is current? How are pilot bookings flagged so they aren't billed, and how is pilot data deleted?
- [ ] Is there still a **new-study registration form**? An older form collected PI, experimenter, ethics status, use type and equipment. Who keeps the list of active projects?
- [ ] **Billing:** what billing information (funding account, invoicing contact) is collected for academic projects, and is a written agreement signed for them, or only for private-sector and off-hours use? (See the billing skill once written.)
- [ ] Which **ethics approvals from other committees** are accepted (multi-site projects approved elsewhere)? Some `studies.json` entries have no `ethic` value. Should they be fixed?
- [ ] Is an SOP in `UNF_SOP` **mandatory** for every study, and who writes it: the MRI technologist, the physicist or the research team?
- [ ] Where is the **UNF default ("master") protocol** stored on the console, and who maintains it?
- [ ] Are `check_session_name.json` and `check_multisession.json` in `bids_configs` still used, or are they replaced by `studies.json`?
- [ ] Is a **BIDS conversion config** expected for every new study, and who writes it?
- [ ] Is the per-session **requisition form** still required on scan day?
- [ ] Who keeps the **safety-training records**, and does training expire or need a refresher?

## Sources

UNF website (`UNFmontreal/unf-montreal.ca`: welcome/ethic, account, safety_guidelines, course/safety_training, your_study/setup_mri/parameters, stimuli, visit, rate), older docs (`UNFmontreal/unfdoc`: 1.3-ethic, 3.3-matosExt, 4.1-forms), `UNFmontreal/UNF_SOP` (template/readme.md, generic/readme.md), `UNFmontreal/bids_configs` (studies.json, per-lab configs), UNF Drive ("Annexe7_Nouvelle Etude", "Formation sécurité"), UNF coordinator emails on CÉS-RNQ scientific reviews (2024) and on setting up a new study protocol (2024), issue UNFmontreal/unf-skills#3.
