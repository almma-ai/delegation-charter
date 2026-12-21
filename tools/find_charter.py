"""Find and check an agent's charter through DELEGATION.md (SPEC.md, "Discovery: DELEGATION.md").

Usage:
  python tools/find_charter.py <directory> [--agent PLATFORM:ID] [--fetch]

Starting at <directory>, the reader looks for DELEGATION.md there and then in
each parent directory, stopping at the repository root (the first directory
holding .git) or the filesystem root. The nearest file that lists the agent
wins. For each charter it finds, it checks that:

  1. the front matter is valid (schema/delegation-md-1.schema.json);
  2. the charter file exists inside the repository and hashes to the stated value;
  3. the charter is valid against the schema for its own spec version;
  4. the id and version in DELEGATION.md match the charter;
  5. if the charter has a binding, its agent_ref matches the entry's agent.

A charter that fails any check is reported as not covering the agent.
Without --fetch nothing is sent over the network: an entry with only a URL is
reported as found but unchecked. Exit codes: 0 every charter checked,
1 a check failed, 2 no DELEGATION.md found.

Requires: pyyaml, jsonschema.
"""
import argparse
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker

FILE_NAME = "DELEGATION.md"
SCHEMA_DIR = Path(__file__).resolve().parent.parent / "schema"


def read_front_matter(path: Path):
    """Return the YAML front matter of a DELEGATION.md file as a dict."""
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("DELEGATION.md must start with a '---' line opening the front matter")
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        raise ValueError("front matter is not closed with a '---' line") from None
    data = yaml.safe_load("\n".join(lines[1:end]))
    if not isinstance(data, dict):
        raise ValueError("front matter must be a YAML mapping")
    return data


def schema_errors(instance, schema_file: Path):
    schema = json.loads(schema_file.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    return [f"{'/'.join(map(str, e.absolute_path)) or '(root)'}: {e.message}" for e in validator.iter_errors(instance)]


def repo_root(start: Path) -> Path:
    for d in [start, *start.parents]:
        if (d / ".git").exists():
            return d
    return Path(start.anchor)


def candidate_files(start: Path):
    root = repo_root(start)
    for d in [start, *start.parents]:
        f = d / FILE_NAME
        if f.is_file():
            yield f
        if d == root:
            return


def sha256(raw: bytes) -> str:
    return "sha256:" + hashlib.sha256(raw).hexdigest()


def check_entry(entry: dict, md_file: Path, root: Path, fetch: bool):
    """Return (status, problems, charter) for one entry. status: checked, failed or unchecked."""
    problems = []
    raw = None
    if "charter" in entry:
        path = (md_file.parent / entry["charter"]).resolve()
        if root not in path.parents:
            return "failed", [f"charter path leaves the repository: {entry['charter']}"], None
        if not path.is_file():
            return "failed", [f"charter file not found: {entry['charter']}"], None
        raw = path.read_bytes()
        if "url" in entry and fetch:
            try:
                with urllib.request.urlopen(entry["url"], timeout=15) as resp:
                    if resp.read() != raw:
                        problems.append("the file at url differs from the charter file")
            except Exception as exc:
                problems.append(f"could not fetch {entry['url']}: {exc}")
    elif fetch:
        try:
            with urllib.request.urlopen(entry["url"], timeout=15) as resp:
                raw = resp.read()
        except Exception as exc:  # network errors are reported, not raised
            return "failed", [f"could not fetch {entry['url']}: {exc}"], None
    else:
        return "unchecked", ["only a URL is given; run with --fetch to check it"], None

    if "hash" in entry and sha256(raw) != entry["hash"]:
        problems.append(f"charter does not match its hash: file is {sha256(raw)}, DELEGATION.md says {entry['hash']}")
    try:
        charter = json.loads(raw)
    except json.JSONDecodeError as exc:
        return "failed", problems + [f"charter is not valid JSON: {exc}"], None

    spec = str(charter.get("spec", ""))
    version = spec.split("/", 1)[1] if spec.startswith("delegation-charter/") else None
    schema_file = SCHEMA_DIR / f"charter-{version}.schema.json"
    if version is None or not schema_file.is_file():
        problems.append(f"no schema for spec '{spec}'")
    else:
        problems += [f"charter {e}" for e in schema_errors(charter, schema_file)]

    if charter.get("id") != entry["id"]:
        problems.append(f"id mismatch: DELEGATION.md says {entry['id']}, charter says {charter.get('id')}")
    if charter.get("version") != entry["version"]:
        problems.append(f"version mismatch: DELEGATION.md says {entry['version']}, charter says {charter.get('version')}")
    binding = charter.get("binding") or {}
    if "agent" in entry and binding.get("agent_ref") and binding["agent_ref"] != entry["agent"]:
        problems.append(f"agent mismatch: DELEGATION.md says {entry['agent']}, binding says {binding['agent_ref']}")
    return ("failed" if problems else "checked"), problems, charter


def find(start: Path, agent: str | None, fetch: bool):
    start = start.resolve()
    root = repo_root(start)
    for md_file in candidate_files(start):
        try:
            data = read_front_matter(md_file)
        except (ValueError, yaml.YAMLError) as exc:
            return md_file, [{"status": "failed", "problems": [str(exc)]}]
        errors = schema_errors(data, SCHEMA_DIR / "delegation-md-1.schema.json")
        if errors:
            return md_file, [{"status": "failed", "problems": [f"front matter {e}" for e in errors]}]
        entries = data["charters"]
        if agent:
            entries = [e for e in entries if e.get("agent") == agent]
            if not entries:
                continue  # this file does not list the agent; keep looking upward
        results = []
        for entry in entries:
            status, problems, charter = check_entry(entry, md_file, root, fetch)
            results.append({
                "agent": entry.get("agent"),
                "id": entry["id"],
                "version": entry["version"],
                "status": status,
                "covers_agent": status == "checked",
                "state": charter.get("state") if charter else None,
                "problems": problems,
            })
        return md_file, results
    return None, []


def main(argv=None):
    parser = argparse.ArgumentParser(description="Find and check an agent's charter through DELEGATION.md.")
    parser.add_argument("directory", type=Path)
    parser.add_argument("--agent", help="only the entry for this agent (platform:identifier)")
    parser.add_argument("--fetch", action="store_true", help="fetch charters given only by URL")
    args = parser.parse_args(argv)

    md_file, results = find(args.directory, args.agent, args.fetch)
    if md_file is None:
        print(json.dumps({"found": None, "charters": []}, indent=2))
        return 2
    print(json.dumps({"found": str(md_file), "charters": results}, indent=2))
    return 0 if all(r["status"] == "checked" for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
