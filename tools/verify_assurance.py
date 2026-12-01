"""Check an assurance opinion (format charter-assurance/0) against the charter it names.

Usage: python tools/verify_assurance.py <opinion.json> <charter.json>

Checks the assurer's Ed25519 signature, that the opinion names this charter's ID
and version, and that the charter file hashes to the value the opinion examined.
Exits non-zero on any failure. Nothing is sent anywhere.
"""
import base64
import hashlib
import json
import sys

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey


def canonical(obj) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def verify(opinion: dict, charter_raw: bytes) -> list[str]:
    problems = []
    body = {k: v for k, v in opinion.items() if k != "signature"}
    try:
        pub = Ed25519PublicKey.from_public_bytes(base64.b64decode(opinion["assurer"]["public_key"].split(":", 1)[1]))
        pub.verify(base64.b64decode(opinion["signature"].split(":", 1)[1]), canonical(body))
    except (InvalidSignature, KeyError, ValueError):
        problems.append("signature does not verify against the assurer's public key")
    charter = json.loads(charter_raw)
    if opinion["charter"]["id"] != charter.get("id") or opinion["charter"]["version"] != charter.get("version"):
        problems.append("opinion names a different charter ID or version")
    if opinion["charter"]["hash"] != "sha256:" + hashlib.sha256(charter_raw).hexdigest():
        problems.append("charter file does not match the hash the opinion examined")
    fp = opinion.get("fingerprint")
    if fp and fp != (charter.get("binding") or {}).get("fingerprint"):
        problems.append("opinion covers a different binding than the charter carries")
    return problems


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as f:
        op = json.load(f)
    with open(sys.argv[2], "rb") as f:
        raw = f.read()
    problems = verify(op, raw)
    for p in problems:
        print("FAIL:", p)
    print("ok" if not problems else "INVALID")
    sys.exit(1 if problems else 0)
