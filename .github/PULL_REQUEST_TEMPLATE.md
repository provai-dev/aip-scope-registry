## Scope Registration PR

### Type of change

- [ ] New community scope(s)
- [ ] Update to existing scope (description, constraints, consent text)
- [ ] Deprecation / retirement of a scope
- [ ] Core scope correction (bug fix)
- [ ] Tooling / CI change

### Scope(s) affected

<!-- List the scope name(s), e.g., `my_tool.read` -->

### Checklist

- [ ] Scope file(s) placed in `scopes/community/` (or `scopes/core/` for AIP WG changes)
- [ ] Filename matches scope `name` field exactly (e.g., `my_tool.read.json`)
- [ ] `uri` field matches `urn:aip:scope:<name>` exactly
- [ ] `consent_display` is a clear, user-facing string (no jargon)
- [ ] `tier` is set correctly (1=bounded-staleness, 2=real-time, 3=enterprise)
- [ ] `destructive: true` if the scope requires an additional confirmation step
- [ ] `constraint_schema` is set (or explicitly `null`) and tested
- [ ] `owner.contact` is a reachable email or GitHub handle
- [ ] `registry.json` regenerated locally: `python3 scripts/build_registry.py`
- [ ] CI passes

### Why this scope?

<!-- What tool or use case does this scope enable? Why doesn't an existing scope cover it? -->

### Security considerations

<!-- What could go wrong if this scope is over-granted? Is `destructive: true` warranted? -->
