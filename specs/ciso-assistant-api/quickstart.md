# CONN-CISO-ASSISTANT-API — Quickstart

Governing spec: [spec.md](spec.md).

## Scenario: every served tool carries its declared effect and closed model

Rows: `CONN-CISO-ASSISTANT-API-R006`.

```bash
uv run --frozen --no-sync pytest tests/test_tool_effects.py
```

Expected: the enumeration test matches every served tool's annotations
against the explicit tool-to-effect table over all served tools and fails
for an undeclared tool; the model test pins the exact field names of every
flagged configuration or credential read and forbids any credential-named
field; the drop test feeds a fake upstream payload whose extra secret-like
field is minted at run time and asserts the allowlist pick drops it.
