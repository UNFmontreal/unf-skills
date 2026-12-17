---
name: google-drive-access
description: Manage who owns and who can open UNF Google files (Drive folders, Docs, Sheets, Forms). Use when UNF staff need to give or remove someone's access to the staff or admin Drive, onboard or offboard a staff member, transfer ownership of a file or form to the UNF account, create or share a new folder or form, fix a file that is "anyone with the link", answer "I can't open this document / I'm asked to request access", or look after the UNF owner account and its 2-step verification.
---

# UNF Google Drive: ownership and access

UNF documents live in Google Drive, and Google Drive has **no shared "UNF" ownership** unless we build it. This skill describes the setup decided in December 2026 (issue #15) and the everyday tasks on top of it.

> Status: being rolled out. Until the checklist in issue #15 is done, many files are still owned by individuals' personal Gmail accounts. Check before assuming a step below already happened.

## The setup

| Piece | What it is | Who uses it |
|---|---|---|
| **UNF owner account** | One Google (Gmail) account that **owns** UNF files, folders and forms. A vault: rarely logged into. Address, recovery details and key holders are in the private repo `UNFmontreal/unf-policies`, never here. | Only the two key holders (the Scientific Director and one designated staff member), to transfer ownership, manage groups, or fix forms. |
| **`unf-admin` Google Group** | Access list for sensitive material: finance, HR, contracts, invoices, ethics, payment register. | Scientific Director, coordinator, anyone the Director approves. |
| **`unf-staff` Google Group** | Access list for staff material: procedures, calendars, forms, staff documents. | All UNF staff. |
| **Personal Google accounts** | What everyone actually works with. | Everyone, every day. |

Both groups are created and owned by the UNF owner account. They mirror the `unf-admin` and `unf-staff` teams on GitHub.

### Why it is set up this way

- **A Drive file has exactly one owner.** A file owned by someone's personal Gmail leaves when they leave, and only they can fix its sharing. So UNF files are owned by an account that never leaves.
- **One owner account, not one per role.** Two accounts would split the files between two owners, double the 2-step verification and recovery upkeep, and solve nothing that groups don't already solve.
- **The owner account is not a shared login.** If several people work from it, every change shows as "UNF" and nobody knows who did what, and the password spreads. People work from their own accounts; access comes from group membership.
- **Groups, not individuals.** Sharing a folder with a group means onboarding and offboarding are one membership change, instead of hunting through hundreds of files.
- **No Shared Drive.** Shared Drives need a Google Workspace subscription, and the UNF has none of its own. Considered and set aside for now.

## Rules

1. **New UNF files and folders are created inside the staff or admin root folders.** They then inherit the group's access. If you created a file in your own My Drive, move it in, then transfer ownership (below).
2. **Share folders with a group, never with individuals.** The only exceptions are external collaborators who need one specific file; share that file with them directly, as Viewer if possible, and remove them when done.
3. **General access is "Restricted".** Never "Anyone with the link", for anything in the admin folder. For staff material, only for things meant to be public (and then they probably belong on the website instead). Link sharing on a folder overrides the restriction for everything inside it (see issue #9).
4. **Send the right link.** For a form, send the *responder* link (`.../forms/d/e/<id>/viewform`, from **Send → link**), never the edit link. People who open an edit link without access get "request access", and the request goes to the owner, who may not read it.
5. **Never write passwords, backup codes or recovery details** in email, Slack, GitHub or this repo. They live in the staff password manager.

## Common tasks

### Give someone access (onboarding)

1. Ask for the email of their Google account (a Gmail, or any address they have registered as a Google account). Without a Google account they can't open shared files.
2. In Google Groups (groups.google.com), signed in as a group manager, open `unf-staff` (or `unf-admin`, only with the Director's approval) → **Members → Add members / Invite**.
3. If it was an invitation, tell them to accept it: access starts only once they have joined.
4. Access to folders can take a few minutes to appear. If they still can't open a file after an hour, check that the file is inside the shared root folder and not in someone's My Drive.
5. Tick "Google Group" in the onboarding checklist of the `unf-accounts` skill.

### Remove access (offboarding)

1. Remove them from `unf-staff` and `unf-admin`.
2. **Before they leave**, have them transfer ownership of every UNF file they own to the UNF owner account (next task). Search Drive for `owner:<their address>` inside the UNF folders to list them.
3. Check direct shares: in each root folder, **Share** should list only the two groups and the owner account. Remove any individual.
4. If they managed a form or a form notification rule, see "Forms" below.

### Transfer ownership to the UNF owner account

The current owner does this, from their own account:

1. Share the file or folder with the UNF owner account as **Editor** (if not already).
2. **Share → next to the owner account → Transfer ownership.** Google sends an ownership request.
3. A key holder signs in to the owner account and accepts the request (in the email, or in Drive → Shared with me).
4. **A folder's ownership does not carry its contents.** Select all files inside (several at once is fine) and transfer them too, subfolder by subfolder.
5. Files owned by someone who has left can't be transferred. Make a copy (the copy belongs to whoever makes it, so do it from the owner account), re-share it, and update links pointing to the old one.

### Create a new form

1. Create it while signed in to the UNF owner account, or create it in the staff folder and transfer ownership right away.
2. Responses: link a response sheet in the same folder.
3. Notifications: turn them on from the owner account (Responses → ⋮ → Get email notifications), or with a notification add-on installed **in the owner account**. The owner account forwards its mail to `admin.unf@criugm.qc.ca`, so the team receives them.
4. Send the responder link (rule 4).

### Forms: "I can't change where notifications go"

Notification settings belong to **the account that turned them on**, not to the form:

- Built-in notifications ("Get email notifications for new responses") always go to that account's own address. They can't be redirected.
- Add-on rules (for example "Email Notifications for Google Forms") are listed only to the person who created them. Another editor opening the add-on sees nothing.

Find out which kind it is from a notification email: sent by **Google Forms** (`forms-receipts-noreply@google.com`) means built-in; sent from a person's address with a custom layout means an add-on rule in that person's account. Fix: whoever owns the setting turns it off, and a key holder turns it on again from the owner account. See issue #13.

### Look after the owner account

- **Two key holders**, each with a hardware security key registered for 2-step verification. Backup codes in the staff password manager.
- **Recovery email** `admin.unf@criugm.qc.ca`; **recovery phone** a key holder's, kept current.
- **Mail forwarding** to `admin.unf@criugm.qc.ca`, so ownership requests, form notifications and security alerts are seen.
- Once a year, and whenever a key holder changes: sign in, check Security → Recent activity, third-party apps with access, recovery details and key holders; remove what is stale; update `unf-policies`.
- When a key holder leaves: register a new key holder's key **before** removing theirs, then change the password and regenerate backup codes.

### Audit permissions

Every few months, and after anyone leaves, list items in the two root folders that are "anyone with the link", shared with individuals, or owned by someone other than the owner account. Fix from the owner account where possible; ask owners to fix the rest. The first audit and its method are in issue #9. Keep the detailed results private: the list of links itself gives access.

## Pitfalls

- **"It's in my folder but I can't fix it."** Owning a folder doesn't make you the owner of files others put in it. Editors can usually change a file's sharing, but not if its owner turned off "Editors can change permissions and share". Then only that owner can fix it.
- **Link sharing deep in a tree.** A single "Anyone with the link" folder deep inside the admin root exposes everything below it, even though the root is restricted.
- **Content that isn't UNF's.** Other labs' or associations' archives found in the UNF folders should be moved out to their owners rather than transferred to the UNF account.
- **Workspace accounts.** A file owned by a university or institute Workspace account (for example a NeuroPoly or CRIUGM Google account) usually can't be transferred to a Gmail account. Copy it instead.

## Open questions

- Which password manager holds the backup codes, and who besides the key holders can open it.
- Whether the coordinator's successor should be a group manager (able to add members) or only a member.
