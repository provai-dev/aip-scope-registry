# AIP Scope Registry

The canonical registry of capability scopes for the
[Agent Identity Protocol (AIP)](https://github.com/provai-dev/aip-spec).

AIP agents declare the actions they are allowed to perform via capability
scopes. This repository is the authoritative source of scope definitions —
maintained by the AIP Working Group for core scopes, and open to community
contributions for tool- and vendor-specific scopes.

---

## How scopes work in AIP

Every AIP agent carries a **Capability Manifest** listing the scopes it has
been granted by a human principal. When the agent presents a **Credential
Token** to a Relying Party, the RP verifies that the token's `aip_scope`
array is a subset of the manifest and that each scope is known to the registry.

Scopes flow via the AIP Registry's `GET /v1/scopes` endpoint, which serves
the contents of `registry.json`. The OAuth URN form (`urn:aip:scope:<name>`)
is used in OAuth `scope` parameters; the short name is used inside AIP tokens.

```
aip_scope (short form, in token):  ["email.read", "calendar.write"]
OAuth scope (URN form):            urn:aip:scope:email.read urn:aip:scope:calendar.write
```

---

## Repository layout

```
scopes/
  core/           ← Normative AIP built-in scopes (changes require an AIP proposal)
  community/      ← Community-registered tool and vendor scopes (PR-based)
schema/
  scope.schema.json   ← JSON Schema every scope file must satisfy
scripts/
  build_registry.py   ← Regenerates registry.json from scopes/
registry.json          ← Machine-readable canonical scope list (auto-generated)
```

---

## Registered scopes

| Scope | Title | Tier | Destructive |
|-------|-------|:----:|:-----------:|
| `email.read` | Read Email | 1 | |
| `email.write` | Draft Email | 1 | |
| `email.send` | Send Email | 2 | ✓ |
| `email.delete` | Delete Email | 2 | ✓ |
| `calendar.read` | Read Calendar | 1 | |
| `calendar.write` | Create and Modify Calendar Events | 1 | |
| `calendar.delete` | Delete Calendar Events | 2 | ✓ |
| `filesystem.read` | Read Files | 1 | |
| `filesystem.write` | Write Files | 2 | |
| `filesystem.execute` | Execute Scripts and Commands | 2 | ✓ |
| `filesystem.delete` | Delete Files | 2 | ✓ |
| `web.browse` | Browse the Web | 1 | |
| `web.forms_submit` | Submit Web Forms | 2 | ✓ |
| `web.download` | Download Files from the Web | 1 | |
| `transactions` | Make Financial Transactions | 2 | ✓ |
| `communicate.whatsapp` | Send WhatsApp Messages | 2 | ✓ |
| `communicate.telegram` | Send Telegram Messages | 2 | ✓ |
| `communicate.sms` | Send SMS Messages | 2 | ✓ |
| `communicate.voice` | Make and Receive Phone Calls | 2 | ✓ |
| `spawn_agents.create` | Create Child AI Agents | 2 | ✓ |
| `spawn_agents.manage` | Manage Child AI Agents | 2 | ✓ |

Full metadata including constraint schemas and consent display strings is in
[`registry.json`](registry.json).

---

## Registering a new scope

Community members may register scopes for their tools and services.

1. Read [CONTRIBUTING.md](CONTRIBUTING.md)
2. Open a [New Scope Proposal issue](.github/ISSUE_TEMPLATE/new-scope.yaml)
   (optional, for early feedback)
3. Add your scope file to `scopes/community/<name>.json`
4. Run `python3 scripts/build_registry.py` to regenerate `registry.json`
5. Submit a PR

CI validates every scope file against `schema/scope.schema.json` and checks
that `registry.json` is up to date.

---

## Spec references

- **AIP-0011 §15.6** — Scope Map Interface and `urn:aip:scope:` namespace
- **AIP-0 §4.5** — Capability Manifest schema and destructive scope rules
- **AIP-0 §7.2** — Token TTL constraints by scope category

---

## License

CC0 1.0 Universal — public domain dedication.
