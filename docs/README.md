# WIC3002 G07 - Ed25519: Signing an Official Digital Notice

Runbook for the group video. It lists every command we run on camera, in order, with the output each one should give. Follow it word for word from a fresh clone.

## What this project shows

The faculty signs `notice.txt` with its Ed25519 private key. Anyone holding `faculty_public.pem` can check that the notice is genuine and unchanged.

- **Test 1:** the original notice verifies as `VALID`.
- **Test 2a:** an attacker changes the exam date. The original signature no longer matches, so the result is `INVALID`.
- **Test 2b:** the attacker signs the edited notice with their own key. It is `INVALID` under the faculty key and `VALID` only under the attacker's key.
- **Fingerprints:** the faculty key and the attacker key have different fingerprints, so a reader can tell which key they were handed.

A valid signature proves integrity (nothing changed) and authenticity (the private key holder signed it). It gives no confidentiality: the notice stays readable by anyone.

## Versions

| Item | Version |
|---|---|
| Python | 3.13.x (tested on 3.13.5 and 3.13.17) |
| cryptography (pyca) | 46.0.4 (pinned in `requirements.txt`) |
| Algorithm | Ed25519 (RFC 8032): 32-byte keys, 64-byte signatures, deterministic signing |
| Key files | PEM. Private key: PKCS8, no encryption. Public key: SubjectPublicKeyInfo |

Check yours after Setup:

```
python --version
pip show cryptography
```

## Files

| File | Owner | Command | Result |
|---|---|---|---|
| keygen.py | M2 | `python keygen.py` | creates `faculty_private.pem` and `faculty_public.pem`; refuses to overwrite an existing private key |
| sign.py | M2 | `python sign.py notice.txt faculty_private.pem` | creates `notice.sig` (64 bytes) |
| verify.py | M4 | `python verify.py notice.txt notice.sig faculty_public.pem` | prints `VALID` or `INVALID`; exit code 0 (VALID), 1 (INVALID) or 2 (usage/file error) |
| attacker.py | M1 | `python attacker.py notice_edited.txt` | creates `attacker_private.pem`, `attacker_public.pem` and `attacker.sig` |
| fingerprint.py | M1 | `python fingerprint.py faculty_public.pem` | prints a short SHA-256 fingerprint of the raw 32-byte key |
| notice.txt, requirements.txt, docs/README.md | M3 | | the test notice, the pinned library version, this runbook |

The scripts, `notice.txt` and `requirements.txt` are in the `demo/` folder. Run every command from inside `demo/`. The scripts create the key and signature files in that folder.

## Setup

### Windows (PowerShell)

```
git clone https://github.com/DaoPhang/WIC3002-G07-Group-Assignment.git
cd WIC3002-G07-Group-Assignment
python -m venv .venv
.venv\Scripts\Activate.ps1
cd demo
pip install -r requirements.txt
```

- In Command Prompt, activate with `.venv\Scripts\activate.bat` instead.
- If PowerShell says running scripts is disabled, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` once in that window, then activate again.

### macOS

```
git clone https://github.com/DaoPhang/WIC3002-G07-Group-Assignment.git
cd WIC3002-G07-Group-Assignment
python3 -m venv .venv
source .venv/bin/activate
cd demo
pip install -r requirements.txt
```

Once the virtual environment is active, `python` works on macOS too, so the commands below are the same on both systems.

Every time you open a new terminal, go to the repo folder, activate the virtual environment again, then `cd demo`. Your prompt shows `(.venv)` when it is active.

## Test 1: successful verification (M3)

**1. Start from a clean folder.** Inside `demo/`: only the scripts, `notice.txt` and `requirements.txt`, with no `.pem` or `.sig` files.

```
dir        (Windows)
ls         (macOS)
```

**2. Show the notice.**

```
type notice.txt        (Windows)
cat notice.txt         (macOS)
```

Expected:

```
FACULTY ACADEMIC NOTICE
-----------------------
Subject: Final Examination Schedule Update

This is to inform all students that the final examination for
WIC3002 - Modern Cryptography has been moved to 15 December 2026.

Students should refer to the official faculty timetable for any
additional details.

Issued by: Faculty Academic Office
Notice ID: WIC3002-G07-EXAM-001
```

**3. Generate the faculty key pair.**

```
python keygen.py
```

Expected:

```
Private key saved to: faculty_private.pem
Public key saved to: faculty_public.pem
Private key size: 32 bytes
Public key size: 32 bytes
```

If `faculty_private.pem` already exists, it prints `Warning: Private key already exists.` and changes nothing. Delete the old `.pem` files first only if you really want a new key.

**4. Sign the notice.**

```
python sign.py notice.txt faculty_private.pem
```

Expected (the hex is different for every key):

```
File Name: notice.txt
File Size: 373 bytes
Signature Size: 64 bytes
Signature (hexadecimal): 83fae317335720320c633ed857387ff07057c17a9ca8539e4841fb8d56191d4737fe0771fa757afabab789d0c69d75e016e3c8f13193327ccdd1a32e33101506
```

Running it again with the same key gives the same hex, because Ed25519 signing is deterministic.

**5. Verify with the faculty public key.**

```
python verify.py notice.txt notice.sig faculty_public.pem
```

Expected:

```
Notice    : notice.txt
Signature : notice.sig
Public key: faculty_public.pem
Algorithm : Ed25519
Signature length: 64 bytes
VALID
```

`verify.py` prints no key or signature values, so unlike the hex in step 4 this output is the same for every key. The exit code is 0 for `VALID`, 1 for `INVALID` and 2 for a usage or file error (for example a missing file, or a private key passed instead of the public key).

**After recording Test 1:** copy `notice.txt`, `notice.sig` and `faculty_public.pem` to Drive > Recordings > Test files, then tell M4. Never upload `faculty_private.pem`.

## Test 2a: changed notice (M4)

Use M3's exact Test 1 files from Drive > Recordings > Test files.

**1. Show that the original is still valid.**

```
python verify.py notice.txt notice.sig faculty_public.pem
```

Expected result: `VALID`.

**2. Make the attacker's copy and change the date.**

```
copy notice.txt notice_edited.txt      (Windows)
cp notice.txt notice_edited.txt        (macOS)
```

Open `notice_edited.txt` in a text editor, change `15 December 2026` to `16 December 2026`, and save. Change nothing else.

**3. Show the difference.**

```
fc.exe notice.txt notice_edited.txt    (Windows)
diff notice.txt notice_edited.txt      (macOS)
```

In PowerShell, type `fc.exe`, not `fc`: plain `fc` runs a different PowerShell command. Expected on macOS:

```
6c6
< WIC3002 - Modern Cryptography has been moved to 15 December 2026.
---
> WIC3002 - Modern Cryptography has been moved to 16 December 2026.
```

**4. Verify the old signature against the edited notice.**

```
python verify.py notice_edited.txt notice.sig faculty_public.pem
```

Expected:

```
Notice    : notice_edited.txt
Signature : notice.sig
Public key: faculty_public.pem
Algorithm : Ed25519
Signature length: 64 bytes
INVALID - the signature does not match this notice and key
```

The output is the same for every key. The signature is still 64 bytes; only the notice changed, so the result is `INVALID`.

## Test 2b: attacker's own key (M4)

**1. The attacker signs the edited notice with a new key.**

```
python attacker.py notice_edited.txt
```

Expected (the hex is different every run):

```
Attacker key pair generated (Ed25519)

Notice signed:   notice_edited.txt (373 bytes)
Private key:     attacker_private.pem  (kept secret, not shown)
Public key:      attacker_public.pem
Signature file:  attacker.sig
Signature size:  64 bytes
Signature (hex): a05bf8fd31a188b909d85be6ea116a11b488aa301fd5d7903deb6b54d672a45872c3c8823fe8435fbd8fa0132e671e1e904deb406481ca34baba453864f9ef0e
Note: running this again creates a NEW attacker key pair and overwrites these files.
```

Run it once only. Each run makes a new attacker key.

**2. Verify the attacker's signature with the faculty key.**

```
python verify.py notice_edited.txt attacker.sig faculty_public.pem
```

Expected:

```
Notice    : notice_edited.txt
Signature : attacker.sig
Public key: faculty_public.pem
Algorithm : Ed25519
Signature length: 64 bytes
INVALID - the signature does not match this notice and key
```

**3. Verify the attacker's signature with the attacker key.**

```
python verify.py notice_edited.txt attacker.sig attacker_public.pem
```

Expected:

```
Notice    : notice_edited.txt
Signature : attacker.sig
Public key: attacker_public.pem
Algorithm : Ed25519
Signature length: 64 bytes
VALID
```

The signature is real, but it only proves the attacker signed it, not the faculty. The output of steps 2 and 3 is the same for every key, even though the attacker key and `attacker.sig` change on every run of `attacker.py`.

**After recording Test 2:** copy `attacker_public.pem` to Drive > Recordings > Test files. Never upload `attacker_private.pem`.

## Fingerprints (M1)

Use `faculty_public.pem` from Test 1 and `attacker_public.pem` from Test 2 (Drive > Recordings > Test files).

```
python fingerprint.py faculty_public.pem
python fingerprint.py attacker_public.pem
```

Expected (the values depend on the keys):

```
File:        faculty_public.pem
Raw key:     32 bytes
Fingerprint: a8ae 5f47 f385 7a53
SHA-256:     a8ae5f47f3857a53e8d3bd164cab7d99d480af39a4ca01318db79e8850546324
```

```
File:        attacker_public.pem
Raw key:     32 bytes
Fingerprint: d4a5 b5c2 a3e2 0ffa
SHA-256:     d4a5b5c2a3e20ffa58abd478ba23b356d54c8ccff7d586a095efa1449f3ded71
```

The fingerprint is the first 16 hex characters of the SHA-256 of the raw 32-byte key. The same key always gives the same fingerprint, and the two keys give completely different ones. Students should compare the faculty fingerprint against a trusted source, such as the faculty's HTTPS portal or the printed handbook.

## Recording settings (everyone)

- Screen resolution 1920 x 1080.
- Terminal font of at least 18 pt, with high contrast (for example dark text on a light background).
- A short working folder path. Check that the terminal prompt shows nothing private.
- Notifications off. Close chat apps, email and browsers with personal tabs.
- Record with OBS Studio (Windows and macOS) or the macOS Screenshot toolbar (Cmd+Shift+5). Save as MP4.
- Never type or paste output by hand, and never edit what the terminal shows. Only waiting time may be cut.
- Show your name on screen while you speak. Use your own voice, no text-to-speech.

## Gotchas

- **Never re-save `notice.txt` after it has been signed.** Some editors add a newline or change line endings, which changes the bytes and breaks the signature for the wrong reason.
- **Line endings:** the repo's `.gitattributes` keeps the bytes of `notice*.txt`, `*.pem` and `*.sig` unchanged, so a notice signed on Windows still verifies on macOS.
- **Private keys:** never print, paste, upload or commit any `*_private.pem` file. No script prints a private key.
- **`attacker.py` overwrites** its key files and signature on every run, so the attacker fingerprint changes each time.

## Before you commit

- Run `git pull` before every `git push`.
- Stage specific files with `git add <file>`. Never use `git add .`.
- Run `git status` and check that only your own files are staged.
- Never commit `.pem`, `.sig`, `notice_edited.txt` or `.DS_Store` files. `.gitignore` covers them, but check anyway.
