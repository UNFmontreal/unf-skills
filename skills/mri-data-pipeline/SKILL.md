---
name: mri-data-pipeline
description: How MRI data flows at the UNF, from the Siemens Prisma-fit console to researchers (session registration, DICOM push, validation, BIDS conversion, defacing, storage, access, backups). Use when UNF staff need to register a session correctly on the console, add or fix a study's BIDS conversion config, find out why a session's data didn't arrive, re-convert a session, give a researcher access to their data, or answer a "where is my data?" question.
---

# UNF MRI data pipeline

Data leaves the **Siemens MAGNETOM Prisma-fit 3T** console (software **XA60A** since March 2025) as DICOM, is received by a **storescp** service on the UNF data server, validated against the per-study rules in `bids_configs`, archived as tarballs, converted to **BIDS** when a config exists, and exposed read-only to the lab's unix group on the UNF Linux servers.

| What | Where |
|---|---|
| Study rules (session-name regex, unix group, ethics) | https://github.com/UNFmontreal/bids_configs/blob/master/studies.json |
| Per-study Dcm2Bids configs | `UNFmontreal/bids_configs/<gid_name>/config_<study>.json` |
| Console SOPs (register patient, correct data before transfer) | https://github.com/UNFmontreal/unf-sop-public (staff copy: `UNFmontreal/UNF_SOP`, `generic/readme.md`) |
| Researcher docs: download your data | https://unf-montreal.ca/en/documentation/your_data/download_data/ |
| Dcm2Bids (maintained by UNF since 2020) | https://github.com/UNFmontreal/Dcm2Bids |
| HeuDiConv fork (`unf_prod` branch used in UNF containers) | https://github.com/UNFmontreal/heudiconv |
| Defacing BIDS-app | https://github.com/UNFmontreal/skullduggery |
| Protocol-compliance check on new BIDS sessions | https://github.com/UNFmontreal/forbids |
| Pipeline containers (heudiconv, deface, dicom_indexer, datalad-apptainer) | https://github.com/UNFmontreal/containers |
| ZFS snapshot to file exporter (for backups) | https://github.com/UNFmontreal/zfs_fuse_snapshot |
| MRI room sensor monitoring (student project, Grafana/Prometheus) | https://github.com/UNFmontreal/scanner-monitoring |
| Support address for users | `support.unf@criugm.qc.ca` |

## Data flow

1. **Booking.** The session name is entered in LibreBooking and must match the study's `regex` in `studies.json` (see the calendar-booking skill).
2. **Register on the console** (can be done ahead): Patient Registration (numpad `0`).
   - `Last Name` = **session name**, exactly as booked. **Never the participant's real name.**
   - `Patient ID`: press `Tab` to auto-generate.
   - DOB, sex, height, weight (mandatory).
   - `Referring physician` = the study's **`gid`** from `studies.json`.
   - `Operator` = operator initials. Then pick the study's program (Head First Supine usually).
3. **Scan**, fill the logbook (LimeSurvey), then **push** the DICOMs to the UNF server (plus PMU physio, spectroscopy and raw data when acquired).
4. **Validation on reception** (storescp service): checks that the GID (`ReferringPhysician`), session name (`PatientName`) and program (`StudyDescription`) match the rules. Mismatches are **posted to Slack**.
5. **Archive**: DICOMs are tarred per session (to spare the filesystem and the backups), and file ownership is set to the lab's group.
6. **BIDS conversion**, only if a config exists for the study in `bids_configs` (Dcm2Bids). HeuDiConv is the other converter used at UNF (CNeuromod-style datalad pipelines).
7. **Defacing** of anatomical images with skullduggery (custom UNF tool; pydeface is no longer used).
8. **Cron job** checks that the logbook was filled for each session.
9. **Access**: everything is readable (read-only) by the lab's group on the UNF Linux servers and DataLad workstations: DICOMs, BIDS, PMU, spectro, raw, biopac, eye-tracking, behavioural. Researchers work there or copy out with `scp`/`rsync`/SFTP.

## Rules

- **No identifying data on the console.** If a real name was entered, correct it **before** transferring (see below). Session names are the only participant identifier that should reach the server.
- **Session name and GID must match `studies.json`** or the data is flagged on reception and won't be routed or converted correctly.
- A study must have a **valid ethics approval number** in `studies.json` and an existing **unix group** on the UNF servers before its first scan.
- Researchers only see their own group's data (file ownership is set by lab).
- After the XA60A upgrade, fMRI and diffusion come as **enhanced DICOM** (no more mosaics). Researchers converting themselves must use recent dcm2niix, heudiconv or Dcm2Bids.

## Common admin tasks

### Add a new study

1. Make sure the lab has a UNF unix group (see the accounts skill) and note its `gid`.
2. Open a PR on `UNFmontreal/bids_configs` adding an entry to `studies.json` (keep it sorted alphabetically, use PCRE named groups):

```json
"<gid_name>_<study>": {
  "regex": "^(?P<study>STUDY)_(?P<subject>[0-9]{3})(_(?P<session>V[1-3]))?$",
  "multisession": 0,
  "gid": <unix group id>,
  "gid_name": "<gid_name>",
  "ethic": "<ethics approval number>"
}
```

   Optional keys seen in the file: `"caregiver_screening": 1` (kids studies, screening for the accompanying caregiver) and `"mri_operator": [...]` (trained research-team operators).
3. If the lab wants automatic BIDS conversion, add `<gid_name>/config_<study>.json` (Dcm2Bids format: `descriptions` matching on `SeriesDescription`, `ImageType`, `EchoTime`, etc.). Test it on a pilot session (new projects get a free pilot).
4. Create the study's program on the console, and tell the RA the session-name pattern.

### Data didn't arrive / researcher can't find a session

1. Check Slack for a **validation error** about that session (wrong GID, session name or program).
2. On the console, open the Patient Browser and check `Last Name` (session name), and `Referring physician` (GID) on the study tab. If wrong: right-click the patient → **Correct** → fix the fields → OK, then **push again**.
3. Check the session was actually sent from the console (transfer queue/status).
4. Check that the study's entry exists in `studies.json` and the regex matches the exact session name (a trailing letter, wrong separator or missing zero is enough to fail).
5. Check that the storescp service and the data server are up. Escalate to the neuroinformatics lead.
6. If the DICOMs arrived but there is no BIDS: check that a Dcm2Bids config exists for that study and that it matches the series descriptions actually acquired.

### Re-convert a session to BIDS

Fix the study's config in `bids_configs` (PR), then re-run the conversion for that session from the archived DICOM tarball. Keep the original DICOMs, never edit them in place.

### Researcher can't access their data

1. Confirm they have a UNF account and are a member of the lab's unix group (the `gid_name` in `studies.json`).
2. Point them to the "Download your MRI data" page: SSH/`rsync` from a terminal, or FileZilla over SFTP, using their UNF login.
3. Data locations on the server (read-only): BIDS (if conversion was set up), recent DICOMs by group, and older (pre-2016) DICOMs as tarballs by group. Use `<data server>` and `<bids root>/<group>`, `<dicom root>/<group>` placeholders in public replies.

### Restore deleted files

Home and data directories are backed up nightly; deleted files can be restored for **one month**. Scratch is not backed up. Requests go to `support.unf@criugm.qc.ca`.

### Phantom QA

Daily stability scans use the session name `YYYY-MM-DD_UNF_Stability_XXCh` (per coil). A daily script picks them up on the server, runs FBIRN-based QA and emails on failure.

## Infrastructure (for IT)

- ZFS file server (expandable, off-site backup) holds the MRI data. `zfs_fuse_snapshot` exposes incremental ZFS snapshots as files so standard backup tools can archive them.
- Central authentication shared by booking, LimeSurvey and the Linux servers.
- 10 Gb network internally and to the Alliance (ex Compute Canada) for heavier compute.
- In progress since 2022 ("ni-dataops"): every session becomes a DataLad dataset; a self-hosted GitLab runs pipelines where **a new session = a merge request** → heudiconv conversion → bids-validator → defacing → MRIQC → forbids, and the merge triggers preprocessing. Data hosted over S3. Containers are built from `UNFmontreal/containers`.

## Open questions (to confirm with Basile)

- [ ] Which pipeline is live today: the storescp + Dcm2Bids scripts, the GitLab/DataLad "ni-dataops" pipeline, or both? For which studies?
- [ ] Where does the storescp/validation code live, and how is it deployed and restarted?
- [ ] Which Slack channel receives the validation errors?
- [ ] Is `UNFmontreal/mercure` used (DICOM routing), or just a fork for evaluation? (No UNF commits on it.)
- [ ] Is `gradcorrect` used? Who holds the Prisma-fit gradient coefficient file? (Fork last updated 2020.)
- [ ] When is defacing applied (all studies or opt-in), and do researchers get the non-defaced images?
- [ ] Console: exact steps and destination node to push DICOMs, PMU, spectro and raw (the SOP section "Transfer data to server" is still empty).
- [ ] How to re-run a conversion for one session (command, which server, which user)?
- [ ] Real values for `<data server>`, `<bids root>`, `<dicom root>`, the backup host and the off-site location (kept internally, not in this repo).
- [ ] Is the "one month" restore window and nightly backup schedule still accurate after the storage migration?
- [ ] Is `check_session_name.json` / `check_multisession.json` still used, or replaced by the named-group regexes in `studies.json`?
- [ ] Status of the MRI-room monitoring (water temperature, flow, humidity): installed? Who gets the alerts?
- [ ] Status of the clinical PACS link project (IUGM) and its effect on DICOM routing.

## Sources

`UNFmontreal/bids_configs` (studies.json, configs, commit history), `UNFmontreal/unf-sop-public` and `UNF_SOP/generic`, UNF website "Download your MRI data" (`UNFmontreal/unf-montreal.ca`), `UNFmontreal/unfdoc` (backups), READMEs and commits of `containers`, `heudiconv` (`unf_prod`), `skullduggery`, `forbids`, `zfs_fuse_snapshot`, `scanner-monitoring`, `mercure`, `gradcorrect`; UNF Drive: "20240718 | UNF scanner workflow", "20230426 | data management @ UNF", "Technical implementation working document", "UNF_SOP_QA", "XA60A-announcement".
