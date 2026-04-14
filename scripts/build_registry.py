#!/usr/bin/env python3
"""
Build registry.json from all scope definition files in scopes/core/ and scopes/community/.

Output format matches the AIP-0011 §15.6 /v1/scopes response schema:
  {
    "version": "1",
    "updated": "<ISO 8601 timestamp>",
    "scopes": {
      "<name>": {
        "uri":              "urn:aip:scope:<name>",
        "description":      "<description>",
        "tier":             <1|2|3>,
        "destructive":      <true|false>,
        "constraint_schema": <object|null>
      },
      ...
    }
  }

Extended fields (title, category, consent_display, max_ttl_seconds, status,
owner, registered_at, updated_at, references) are also included to support
rich tooling and documentation generation.
"""

import json
import os
import sys
from datetime import datetime, timezone


SCOPE_DIRS = ["scopes/core", "scopes/community"]
OUTPUT_FILE = "registry.json"


def load_scopes():
    scopes = {}
    errors = []

    for scope_dir in SCOPE_DIRS:
        if not os.path.isdir(scope_dir):
            continue
        for fname in sorted(os.listdir(scope_dir)):
            if not fname.endswith(".json"):
                continue
            path = os.path.join(scope_dir, fname)
            try:
                with open(path) as f:
                    data = json.load(f)
            except json.JSONDecodeError as e:
                errors.append(f"{path}: invalid JSON — {e}")
                continue

            name = data.get("name")
            if not name:
                errors.append(f"{path}: missing 'name' field")
                continue

            if name in scopes:
                errors.append(f"{path}: duplicate scope name '{name}' (already registered by {scopes[name]['_source']})")
                continue

            # Skip retired scopes from the /v1/scopes output
            if data.get("status") == "retired":
                print(f"  ⏭  skipping retired scope: {name}", file=sys.stderr)
                continue

            data["_source"] = path
            scopes[name] = data

    return scopes, errors


def build_registry(scopes):
    registry = {
        "version": "1",
        "updated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "scopes": {},
    }

    for name in sorted(scopes.keys()):
        s = scopes[name]
        entry = {
            "uri": s["uri"],
            "title": s.get("title", ""),
            "description": s["description"],
            "consent_display": s.get("consent_display", ""),
            "tier": s["tier"],
            "destructive": s["destructive"],
            "category": s.get("category"),
            "constraint_schema": s.get("constraint_schema"),
            "status": s.get("status", "active"),
            "owner": s.get("owner", {}),
            "registered_at": s.get("registered_at"),
        }
        if s.get("max_ttl_seconds"):
            entry["max_ttl_seconds"] = s["max_ttl_seconds"]
        if s.get("updated_at"):
            entry["updated_at"] = s["updated_at"]
        if s.get("references"):
            entry["references"] = s["references"]
        if s.get("deprecated_by"):
            entry["deprecated_by"] = s["deprecated_by"]

        registry["scopes"][name] = entry

    return registry


def main():
    print("Building AIP scope registry...", file=sys.stderr)
    scopes, errors = load_scopes()

    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)

    registry = build_registry(scopes)

    with open(OUTPUT_FILE, "w") as f:
        json.dump(registry, f, indent=2)
        f.write("\n")

    total = len(registry["scopes"])
    core = sum(1 for s in scopes.values() if s["_source"].startswith("scopes/core"))
    community = total - core
    print(f"✅ Generated {OUTPUT_FILE}: {total} scopes ({core} core, {community} community)", file=sys.stderr)


if __name__ == "__main__":
    main()
