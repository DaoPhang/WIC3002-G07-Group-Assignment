import sys
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey


def main():
    # Check the argument count before touching sys.argv; otherwise a missing
    # argument would crash with an IndexError instead of a clear message.
    # Exit codes: 0 = VALID, 1 = INVALID, 2 = usage or file error.
    if len(sys.argv) != 4:
        print("Usage: python verify.py <notice> <signature> <public_key.pem>")
        sys.exit(2)
    notice_path, sig_path, key_path = sys.argv[1], sys.argv[2], sys.argv[3]

    # Read all three files in binary mode ("rb") so we verify the exact bytes
    # on disk. Text mode could change line endings (\r\n vs \n) or the
    # encoding, and then a genuine notice would fail for the wrong reason.
    # OSError also covers a folder or an unreadable path, not only a missing file.
    try:
        with open(key_path, "rb") as f:
            key_data = f.read()
        with open(notice_path, "rb") as f:
            message = f.read()
        with open(sig_path, "rb") as f:
            signature = f.read()
    except FileNotFoundError as e:
        print("File not found:", e.filename)
        sys.exit(2)
    except OSError as e:
        print(f"Error: cannot read '{e.filename}' (is it a folder or unreadable?).")
        sys.exit(2)

    # Parse the PEM into a public key object. If the file is not a PEM public
    # key (for example faculty_private.pem or a text file), show a one-line
    # error instead of a traceback. The file's contents are never printed.
    try:
        public_key = serialization.load_pem_public_key(key_data)
    except ValueError:
        print(f"Error: '{key_path}' is not a valid PEM public key.")
        sys.exit(2)

    # Only accept Ed25519 keys. Another key type (e.g. RSA) has a different
    # verify() signature and would otherwise crash with a TypeError.
    if not isinstance(public_key, Ed25519PublicKey):
        print(f"Error: '{key_path}' is not an Ed25519 public key.")
        sys.exit(2)

    print("Notice    :", notice_path)
    print("Signature :", sig_path)
    print("Public key:", key_path)
    print("Algorithm : Ed25519")
    # A genuine Ed25519 signature is always 64 bytes (RFC 8032).
    print("Signature length:", len(signature), "bytes")

    # Verify the raw notice bytes directly. Ed25519 hashes internally
    # (SHA-512), so we must NOT hash the notice ourselves first; sign.py and
    # attacker.py also sign the raw bytes. A wrong key, a changed notice or a
    # signature of the wrong length all raise InvalidSignature.
    try:
        public_key.verify(signature, message)
    except InvalidSignature:
        print("INVALID - the signature does not match this notice and key")
        sys.exit(1)
    else:
        print("VALID")
        sys.exit(0)


if __name__ == "__main__":
    main()
