# CONN-CISO-ASSISTANT-API — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Level | Setup and input | Expected observation | Evidence |
|---|---|---|---|---|---|
| T-001 | `CONN-CISO-ASSISTANT-API-R001` | Unit | Read `pyproject.toml`. | Every SDK requirement uses scion-sdk with a floor of 0.5.6 or higher and preserves the credential resolver contract. | `tests/test_credential_refs.py::test_sdk_floor_is_declared` |
| T-002 | `CONN-CISO-ASSISTANT-API-R002` | Integration | `OPENBAO_ADDR` set, `OPENBAO_TOKEN_REF` unset, `env://` username and password references. | `get_client` returns an `Api` client. | `tests/test_credential_refs.py::test_env_refs_resolve_with_openbao_addr_and_no_token_ref` |
| T-003 | `CONN-CISO-ASSISTANT-API-R003` | Unit | Mocked HTTP session; username with and without `@`; a configured token. | Login hits the headless route, sends the right identity key, returns `meta.access_token`; a configured token makes no request. | `tests/test_auth.py::test_headless_login_returns_access_token` `tests/test_auth.py::test_configured_token_skips_login` |

## Negative and boundary cases

A blank `OPENBAO_TOKEN_REF` behaves as unset.

## Quality and release proof

Run `pytest tests/test_credential_refs.py`. Run `pipelines-hook spec-standard`.
| T-004 | `CONN-CISO-ASSISTANT-API-R004` | `tests/test_fleet_name.py::test_connector_name_is_the_fleet_name` | Every connector name in the package is `ciso-assistant-mcp`. |

## Row test entries

- `CONN-CISO-ASSISTANT-API-R005`: `tests/test_scion_0_17.py::test_the_scion_sdk_0_17_line_is_served` — parses pyproject.toml, asserts every scion-sdk requirement holds >=0.17.1,<0.18, reads uv.lock for a resolved 0.17.x scion-sdk, and imports the SDK RefusalError the served refusals ride on.
- `CONN-CISO-ASSISTANT-API-R006`: `tests/test_tool_effects.py::test_every_served_tool_has_its_declared_effect` — builds the served surface, asserts every served tool's annotations match the explicit tool-to-effect table (writes and value-bearing tools destructive, provably clean reads read-only) and fails for an undeclared tool; `tests/test_tool_effects.py::test_configuration_and_credential_reads_carry_closed_named_models` — asserts every flagged configuration/credential read is served the closed JSON schema of its named allowlist model with exact field names and no field named secret/token/password/key/credential; `tests/test_tool_effects.py::test_fake_upstream_secret_field_is_dropped` — feeds a fake upstream payload whose extra secret-like field is minted at run time and asserts the field is dropped by the allowlist pick.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-CISO-ASSISTANT-API-R005` | n/a: the row reads a manifest and a lock, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: the manifest and the lock resolve whole or not at all | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-CISO-ASSISTANT-API-R005` (the bound test fails when a pin leaves the 0.17 line or the lock resolves another line) |
| `CONN-CISO-ASSISTANT-API-R006` | n/a: the row reads the operation manifest and the served surface, it takes no input | n/a: scion-sdk >=0.17.1 supplies `destructive_operation` and the vendored spec supplies the response schemas; no row of this spec is a dependency | n/a: the surface is built once per test, single-threaded | n/a: the mechanism declares whole or raises at import; the enumeration test fails for any undeclared tool | n/a: declaring and serving effects is a pure registration-time act | n/a: no I/O beyond building the served surface in-process | n/a: the row holds no credential; it gates value-bearing tools behind the SDK's live caller confirmation and never confirms on the caller's behalf | `CONN-CISO-ASSISTANT-API-R006` (the bound tests fail when a declaration is removed, a model gains a credential-named field, or a flagged read is served without its closed schema) |
