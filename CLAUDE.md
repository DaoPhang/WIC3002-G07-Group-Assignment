# CLAUDE.md: WIC3002 G07 Group Assignment

## Rules for Claude (read first)

1. **Do not assume. Ask.** If anything is unclear, missing, or conflicts with this file or the task doc, stop and ask the user (Dao Phang, M1). This covers file names, commands, who owns a file, deadlines, output wording, and whether to merge, commit or push. Do not fill gaps with guesses.
2. **Check this file before every task.** Check which member owns the work, which files they may touch, and the deadline. Then act.
3. **Source of truth:** the Google Doc "WIC3002 G07 Task Distribution":
   https://docs.google.com/document/d/1NR-QiBP2YDCuclb2LhrY_jB05LTjOuUJaq7ZS_GNix8/edit?tab=t.0
   It has a main tab and one tab per member (M1 to M4). If the doc and this file disagree, the doc wins. Tell the user about the difference and ask before updating this file.
4. The user is **M1, Tan Dao Phang (leader)**. GitHub: DaoPhang. Do not do another member's tasks unless the user asks you to.
5. Never merge, push, or commit without the user's go-ahead.

## Project

- **Topic:** Ed25519, Signing an Official Digital Notice.
- **Story:** The faculty posts "Final exam moved to 15 Dec" as `notice.txt` with `notice.sig`. An attacker edits the date.
- **Deliverable:** one 8 to 10 minute video, `WIC3002_G07_ModernCrypto.mp4` (or one unlisted link). It is submitted once on Spectrum by Week 10.
- **Ground rules:**
  - Use real screen recordings and our own voices (no text-to-speech).
  - Use fake data only.
  - Show each member's name on screen while they speak.
  - Never edit or fake terminal output. Only waiting time may be cut.
- **Library:** Python 3 with `cryptography` (pyca). M3 pins the exact version in `requirements.txt`.
- All times are Malaysia time.

## Members

| Role | Name | On camera |
|---|---|---|
| M1 (Leader) | Tan Dao Phang | 0:00 to 1:00 intro; 8:30 to 9:30 limitation and improvement; 9:30 to 10:00 conclusion |
| M2 | An Jun Li | 1:00 to 2:30 Ed25519 method; 7:30 to 8:30 explaining the results |
| M3 | Aisya Antwon | 2:30 to 5:00 Test 1 (successful verification) |
| M4 | Teow Yan Ping | 5:00 to 7:30 Test 2 (changed notice and attacker key both fail) |

## Shared interface (fixed after 25 Nov; any change needs the group told)

Run every script from one shared folder.

| File | Owner | Command | Result |
|---|---|---|---|
| keygen.py | M2 | `python keygen.py` | creates `faculty_private.pem` and `faculty_public.pem`; refuses to overwrite an existing private key |
| sign.py | M2 | `python sign.py notice.txt faculty_private.pem` | creates `notice.sig` (64 bytes) |
| verify.py | M4 | `python verify.py notice.txt notice.sig faculty_public.pem` | prints `VALID` or `INVALID`; exit code 0 or 1; catches `InvalidSignature` |
| attacker.py | M1 | `python attacker.py notice_edited.txt` | creates `attacker_private.pem`, `attacker_public.pem` and `attacker.sig` |
| fingerprint.py | M1 | `python fingerprint.py faculty_public.pem` | prints a short SHA-256 fingerprint of the raw 32-byte key |

M3 owns `notice.txt`, `requirements.txt` and `README.md` (the runbook).

Key settings:
- Ed25519, with PEM key files.
- Private key: PKCS8, no encryption.
- Public key: SubjectPublicKeyInfo.
- Files are read and written in binary mode (`rb`/`wb`).
- No script ever prints a private key.

Planned repo layout: `README.md`, `requirements.txt`, `notice.txt`, `keygen.py`, `sign.py`, `verify.py`, `attacker.py`, `fingerprint.py`, `.gitignore`.

## Tasks per member

### M1: Tan Dao Phang (Leader, the user)
- Set up the shared workspace (due Wed 25 Nov):
  - Private GitHub repo with all members as collaborators, plus `.gitignore`.
  - Drive folder with the subfolders Narration scripts, Recordings (with a Test files subfolder) and Final video.
  - Confirm the shared interface, then post the links.
- Write `attacker.py` and `fingerprint.py` (due Sat 5 Dec, 11.59 PM).
  - Check: `verify.py` with the attacker key prints VALID, and with the faculty key prints INVALID.
  - Check: the two fingerprints differ, and the same file always gives the same fingerprint.
- Full end-to-end check (due Thu 10 Dec, 12.00 PM):
  - Clone into a new, empty folder and follow M3's README word for word.
  - Report any problem to the script's owner the same day.
  - Then declare the code **frozen**. After that, any change needs M1's approval.
- Narration script `G07_M1_narration`, about 330 to 380 words (due Fri 11 Dec, 11.59 PM). Then read the other members' scripts.
- Recordings (due Mon 14 Dec, 12.00 PM): `G07_M1_part1_intro`, `G07_M1_part2_limitation`, `G07_M1_part3_conclusion`. The fingerprint demo uses the `faculty_public.pem` from Test 1 and the `attacker_public.pem` from Test 2, both from Drive > Recordings > Test files.
- Review M4's assembled video (Wed 16 to Thu 17 Dec). Check that:
  - The length is 8:00 to 10:00, and G07, the title and all names appear.
  - The tests are real runs, and the library name, version and settings are visible.
  - References and the AI-use statement appear at the end, and the audio works all the way through.
- Submit on Spectrum (due Thu 17 Dec, 11.59 PM).
  - The file is named `WIC3002_G07_ModernCrypto.mp4`.
  - If you submit a link, set it to "Anyone with the link can view" and test it in a private window.
  - Post a screenshot of the confirmation in the group chat.
- Talking points:
  - Intro: integrity and authenticity are protected; there is no confidentiality.
  - Limitation: you must trust the faculty public key. Improvement: compare the fingerprint against a trusted source (an HTTPS portal or a printed handbook).
  - Conclusion: references, the AI-use statement (must say Claude planned the tasks and wrote the code skeletons), and who did what.

### M2: An Jun Li
- Write `keygen.py` and `sign.py` (due Tue 1 Dec, 11.59 PM). Commit only those two files.
- Check: running `sign.py` twice gives the same signature hex (deterministic). Changing one character gives a completely different signature. `keygen.py` refuses to overwrite an existing key.
- Fix anything M1's end-to-end check reports, the same day (Thu 10 Dec, 12.00 PM).
- Narration script `G07_M2_narration` (due Fri 11 Dec). Recordings `G07_M2_part1_method` and `G07_M2_part2_results` (due Mon 14 Dec, 12.00 PM).
- On camera:
  - Method: RFC 8032, 32-byte keys, 64-byte signatures, deterministic signing. Show `python --version`, `pip show cryptography` and the key settings.
  - Results: what VALID and INVALID meant in each test. A valid signature proves integrity and authenticity but gives no confidentiality. Leave the public-key trust point to M1.

### M3: Aisya Antwon
- Write `notice.txt` and `requirements.txt` (due Fri 27 Nov, 11.59 PM).
  - `notice.txt`: fake data, UTF-8, exam date **15 December 2026**. Never re-save it after it has been signed.
  - `requirements.txt`: one line, `cryptography==<exact version>`.
- Write the runbook `README.md`, tested from a clean folder (due Tue 8 Dec, 11.59 PM). Sections:
  - Versions, then Setup (Windows and macOS).
  - Test 1, Test 2a, Test 2b and Fingerprints, each with its expected output.
  - Recording settings: 1920x1080, terminal font of 18 pt or larger with high contrast, a short folder path, notifications off, OBS or Cmd+Shift+5, saved as MP4.
- Fix any runbook problem M1 reports, the same day (Thu 10 Dec, 12.00 PM).
- Narration script `G07_M3_narration` (due Fri 11 Dec).
- Record Test 1 with the frozen code (due Sun 13 Dec, 12.00 PM).
  - Shot list: clean folder, then the notice, then `keygen.py`, then `sign.py`, then `verify.py` showing VALID.
  - Upload `G07_M3_test1`.
  - Copy `notice.txt`, `notice.sig` and `faculty_public.pem` to Drive > Recordings > Test files. Never upload the private key.
  - Tell M4 the files are ready.
- Voice-over `G07_M3_voiceover` (due Mon 14 Dec, 12.00 PM).

### M4: Teow Yan Ping
- Write `verify.py` (due Sat 5 Dec, 11.59 PM). Commit only that file.
  - Print the three file names and the signature length before the result.
  - A wrong key prints INVALID, not a Python traceback.
- Fix anything M1's end-to-end check reports, the same day (Thu 10 Dec, 12.00 PM).
- Narration script `G07_M4_narration` (due Fri 11 Dec).
- Record Test 2 with the frozen code and M3's exact Test 1 files (due Sun 13 Dec, 12.00 PM).
  - Start by showing the original notice is VALID.
  - Make the edit (15 to 16 December) and show it with `fc` or `diff`.
  - 2a: the old signature on the edited notice gives INVALID.
  - 2b: run `attacker.py`. The attacker signature gives INVALID with the faculty key and VALID with the attacker key.
  - Upload `G07_M4_test2` and copy `attacker_public.pem` to Test files.
- Voice-over `G07_M4_voiceover`, the references and the AI-use statement (due Mon 14 Dec, 12.00 PM).
  - References: RFC 8032, the pyca/cryptography Ed25519 docs, NIST FIPS 186-5 and the Python hashlib docs.
- Assemble the full video (due Wed 16 Dec, 12.00 PM).
  - Order: M1 intro, M2 method, M3 Test 1, M4 Test 2, M2 results, M1 limitation, M1 conclusion.
  - Export as 1080p MP4 named `WIC3002_G07_ModernCrypto.mp4` into Drive > Final video.
  - Make M1's fixes by Thu 17 Dec.

## Group deadlines

| Milestone | Owner | Date |
|---|---|---|
| Scripts working | M1 | Thu 10 Dec 2026, 12.00 PM |
| Test 1 and Test 2 recorded | M3, M4 | Sun 13 Dec 2026, 12.00 PM |
| Narration parts recorded | All | Mon 14 Dec 2026, 12.00 PM |
| Full video assembled | M4 | Wed 16 Dec 2026, 12.00 PM |
| Submit on Spectrum | M1 | Thu 17 Dec 2026, 11.59 PM |

## Repo conventions

- Each member commits only their own files. Run `git pull` before every `git push`.
- Stage specific files with `git add <file>`. Never use `git add .`. Check `git status` before you commit.
- Never commit `.pem`, `.sig` or `notice_edited.txt` files (`.gitignore` covers them), or OS junk files such as `.DS_Store`.
- `.gitattributes` keeps the bytes of `notice*.txt`, `*.pem` and `*.sig` unchanged, so CRLF vs LF never breaks a signature.
- Each member runs all the scripts once on their own laptop.
