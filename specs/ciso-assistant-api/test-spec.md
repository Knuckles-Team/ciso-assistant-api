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

- `CONN-CISO-ASSISTANT-API-R005`: `tests/test_scion_sdk_served.py::test_the_installed_scion_sdk_satisfies_every_declared_requirement` — reads every scion-sdk requirement from pyproject.toml, asserts the installed scion-sdk satisfies each, and drives the SDK RefusalError the served refusals ride on.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-CISO-ASSISTANT-API-R005` | n/a: the row reads a manifest and the installed distribution, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: an unsatisfied requirement fails the bound test whole | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-CISO-ASSISTANT-API-R005` (the bound test fails when the installed scion-sdk leaves a declared range) |
