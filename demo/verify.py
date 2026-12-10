import sys
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization


def main():
    if len(sys.argv) != 4:
        print("Usage: python verify.py <notice> <signature> <public_key.pem>")
        sys.exit(2)
    notice_path, sig_path, key_path = sys.argv[1], sys.argv[2], sys.argv[3]

    try:
        with open(key_path, "rb") as f:
            public_key = serialization.load_pem_public_key(f.read())
        with open(notice_path, "rb") as f:
            message = f.read()
        with open(sig_path, "rb") as f:
            signature = f.read()
    except FileNotFoundError as e:
        print("File not found:", e.filename)
        sys.exit(2)

    print("Notice    :", notice_path)
    print("Signature :", sig_path)
    print("Public key:", key_path)
    print("Signature length:", len(signature), "bytes")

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