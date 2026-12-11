# CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R001` | `tests/test_default_content_surfaces.py` | The listings include the packaged skills, ontology and prompts. |
| T-002 | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R003` | `tests/test_pack_extends_core.py` | No core term is redeclared and no retired IRI base remains. |

## Rows awaiting bound tests
- `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R002`: planned proof `tests/test_access_contracts.py::test_competency_contracts_certified`. Expected: The ontology certification passes and each recording validates against its contract's key and column names.. Refusal: A recording with a column missing from the ontology or a contract without ac:pagination fails..

## Row test entries

- `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R001.1`: `tests/test_default_content_surfaces.py::test_default_content_surfaces` must observe the production server still listing the packaged prompts and rendering `contracts.ttl` from the split declaration modules, with the served tool surface unchanged.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R001.1` | n/a: the split changes no input handling | n/a: the declaration modules import only the SDK contract vocabulary | n/a: the declarations are literal tuples read at load time; no shared mutable state | n/a: a module that cannot be imported fails the server start, never a partial surface | n/a: the declarations are static literal data | n/a: the declaration modules add no request path | n/a: the split adds no authorization boundary | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R001` |
