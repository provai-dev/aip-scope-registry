# Contributing to the AIP Scope Registry

The AIP Scope Registry is a community-maintained list of capability scopes
for the [Agent Identity Protocol](https://github.com/provai-dev/aip-spec).
Any organisation or individual may register a scope for their tool or service.

---

## Before you register

1. **Check existing scopes.** Browse [`registry.json`](registry.json) or
   `scopes/` to confirm no existing scope covers your use case.
2. **Read AIP-0011 §15.6** in the
   [v0.3 spec](https://github.com/provai-dev/aip-spec/blob/main/spec/v0.3/aip-spec.md)
   for the normative scope URI format and `/v1/scopes` response schema.
3. **Open an issue first** (optional but recommended) using the
   [New Scope Proposal](.github/ISSUE_TEMPLATE/new-scope.yaml) template to
   get early feedback before writing the full file.

---

## Scope name conventions

| Pattern | Example | Use for |
|---------|---------|---------|
| `<verb>` | `transactions` | Standalone action with no sub-scopes |
| `<resource>.<action>` | `email.read` | Resource + read/write/delete |
| `<vendor>.<resource>.<action>` | `github.issues.read` | Vendor-namespaced community scopes |
| `<category>.<channel>` | `communicate.whatsapp` | Channel-specific communication |

Rules:
- Lowercase letters, digits, and underscores within segments; dots as separators.
- No hyphens — use underscores (`my_tool.read`, not `my-tool.read`).
- Vendor-prefixed names (`acme.*`) are first-come, first-served. Contact
  `aip@provai.dev` to reserve a vendor namespace.

---

## File format

Each scope is a single JSON file in `scopes/community/` named `<scope-name>.json`.
It must conform to [`schema/scope.schema.json`](schema/scope.schema.json).

Minimal example (`scopes/community/github.issues_read.json`):

```json
{
  "name": "github.issues_read",
  "uri": "urn:aip:scope:github.issues_read",
  "title": "Read GitHub Issues",
  "description": "Read issue titles, bodies, labels, and comments from authorised GitHub repositories.",
  "consent_display": "Read your GitHub issues and comments",
  "tier": 1,
  "destructive": false,
  "category": "custom",
  "constraint_schema": {
    "type": "object",
    "properties": {
      "repo_allowlist": {
        "type": "array",
        "items": { "type": "string" },
        "description": "GitHub repos the agent may access (e.g., 'org/repo')."
      }
    }
  },
  "status": "active",
  "owner": {
    "name": "Acme Corp",
    "url": "https://acme.com",
    "contact": "@acme-bot"
  },
  "registered_at": "2026-04-14",
  "references": [
    "https://docs.github.com/en/rest/issues"
  ]
}
```

---

## Tier and destructive guidelines

| Scope does... | Tier | Destructive |
|---------------|------|-------------|
| Read-only, no external side effects | 1 | false |
| Writes that are reversible | 1 | false |
| Sends messages / communicates externally | 2 | true |
| Makes financial transactions | 2 | true |
| Executes code or deletes data | 2 | true |
| Regulated / enterprise (healthcare, finance) | 3 | depends |

When in doubt, pick the higher tier and set `destructive: true`. Reviewers
can relax this; it is harder to tighten after adoption.

---

## Submitting a PR

1. Fork this repo and create a branch named `scope/<your-scope-name>`.
2. Add your scope file to `scopes/community/`.
3. Regenerate `registry.json`:
   ```
   python3 scripts/build_registry.py
   ```
4. Commit both the scope file and the updated `registry.json`.
5. Open a PR using the [PR template](.github/PULL_REQUEST_TEMPLATE.md).
6. CI will validate your JSON against the schema and check the registry
   is up to date.

---

## Review criteria

Maintainers will approve a scope PR when:

- The scope name is unique, follows conventions, and is meaningfully distinct
  from existing scopes.
- `tier` and `destructive` are correctly assigned.
- `consent_display` is clear to a non-technical user.
- `constraint_schema` covers the fields agents actually need.
- `owner.contact` is reachable.
- Security considerations have been addressed.

Core scope changes (`scopes/core/`) require an accepted AIP proposal in
[aip-spec](https://github.com/provai-dev/aip-spec) before merging.

---

## Retiring a scope

Set `status: "deprecated"` or `"retired"` and add `deprecated_by` pointing
to the replacement scope. Deprecated scopes remain in `registry.json` so
existing tokens continue to validate; retired scopes are omitted from the
`/v1/scopes` response.
