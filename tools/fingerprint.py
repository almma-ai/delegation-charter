"""Compute an agent-config/1 fingerprint (SPEC.md, "Binding: the agent fingerprint").

Usage: python tools/fingerprint.py <agent-config.json>

The input is the agent's configuration as the platform stores it, reduced to the
five keys the method defines. Nothing is sent anywhere; the script prints the
fingerprint only.
"""
import hashlib
import json
import sys

KEYS = ("instructions", "model", "tools", "knowledge", "settings")


def canonical(obj) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def fingerprint(config: dict) -> str:
    missing = [k for k in KEYS if k not in config]
    if missing:
        raise ValueError(f"agent-config/1 needs all five keys; missing: {', '.join(missing)}")
    body = {
        "instructions": config["instructions"],
        "model": config["model"],
        "tools": sorted(config["tools"]),
        "knowledge": sorted(config["knowledge"]),
        "settings": config["settings"],
    }
    return "sha256:" + hashlib.sha256(canonical(body)).hexdigest()


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as f:
        print(fingerprint(json.load(f)))
