# CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R001` | `tests/test_default_content_surfaces.py` | The listings include the packaged skills, ontology and prompts. |
| T-002 | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R003` | `tests/test_pack_extends_core.py` | No core term is redeclared and no retired IRI base remains. |
| T-003 | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R006` | `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` |
| T-004 | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R006` | `tests/test_repo_video_source.py::test_the_video_source_stays_inside_the_sentence_ceiling` |
| T-005 | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R006` | `tests/test_repo_video_source.py::test_the_video_source_names_its_grounding` |
| T-006 | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R006` | `tests/test_repo_video_source.py::test_the_video_source_holds_no_private_content` |
| T-007 | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R007` | `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` |
| T-008 | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R007` | `tests/test_repo_video_source.py::test_the_readme_links_the_video_by_release_asset_url` |
| T-009 | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R008` | `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` |
| T-010 | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R008` | `tests/test_repo_video_source.py::test_the_video_source_stays_inside_the_sentence_ceiling` |
| T-011 | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R008` | `tests/test_repo_video_source.py::test_the_video_source_names_its_grounding` |
| T-012 | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R008` | `tests/test_repo_video_source.py::test_the_video_source_holds_no_private_content` |
| T-013 | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R009` | `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` |
| T-014 | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R009` | `tests/test_repo_video_source.py::test_the_readme_links_the_video_by_release_asset_url` |

## Rows awaiting bound tests
- `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R002`: planned proof `tests/test_access_contracts.py::test_competency_contracts_certified`. Expected: The ontology certification passes and each recording validates against its contract's key and column names.. Refusal: A recording with a column missing from the ontology or a contract without ac:pagination fails..

## Row test entries

- `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R008`: `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` (with the ceiling, grounding and privacy tests beside it): the committed source validates against its shape, stays inside the sentence ceiling, names the document each sentence echoes, and holds no private content.
- `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R009`: `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` (with the release-asset embed test beside it): the recorded scene content digest matches the committed scene sources, and the README links the video by release asset URL.

- `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R006`: `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` (with the ceiling, grounding and privacy tests beside it): the committed source validates against its shape, stays inside the sentence ceiling, names the document each sentence echoes, and holds no private content.
- `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R007`: `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` (with the release-asset embed test beside it): the recorded scene content digest matches the committed scene sources, and the README links the video by release asset URL.

- `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R001.1`: `tests/test_default_content_surfaces.py::test_default_content_surfaces` must observe the production server still listing the packaged prompts and rendering `contracts.ttl` from the split declaration modules, with the served tool surface unchanged.
- `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R004`: `tests/test_surface_aggregator.py::test_the_served_surface_is_byte_identical` (planned): the served surface reads byte-identical through the declaration module alone and through the aggregator's reachable modules.

- `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R005`: `tests/test_link_emission.py::test_assessments_of_one_control_share_the_control_key_node` and `tests/test_link_emission.py::test_an_unusable_control_reference_refuses_its_edge_not_the_run` and `tests/test_link_emission.py::test_the_assessment_source_declares_one_anchor_edge_the_contract_accepts` and `tests/test_link_emission.py::test_an_assessment_carries_its_framework_slug_and_reference` and `tests/test_link_emission.py::test_the_assessment_list_call_adds_the_control_key` and `tests/test_link_emission.py::test_the_served_resources_declaration_carries_the_edge` — the declared edge is accepted by the contract and served in the resources declaration, assessments of one control share one key node, the list call carries the control key, and an unusable reference is refused for that edge only.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R001.1` | n/a: the split changes no input handling | n/a: the declaration modules import only the SDK contract vocabulary | n/a: the declarations are literal tuples read at load time; no shared mutable state | n/a: a module that cannot be imported fails the server start, never a partial surface | n/a: the declarations are static literal data | n/a: the declaration modules add no request path | n/a: the split adds no authorization boundary | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R001` |
| `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R004` | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R004` (a malformed aggregator re-export refuses at the reader, naming the module and the line). | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R004` (the reader follows the aggregator's in-package imports; without the reachable modules it reads nothing rather than a partial surface). | n/a: the audit reads the package offline and holds no shared state. | n/a: the audit reads every reachable module in one run and reports all gaps at once. | n/a: the read is deterministic over the package content. | n/a: the read sets no limit and walks the package only. | n/a: the audit reads the package and holds no credentials. | n/a: the re-export is a module shape inside the package; a rollback restores the single-module declaration file. |
| `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R005` | a reference with no usable control form: that edge is refused `LINK_KEY_INVALID` and counted; an assessment with no framework or reference emits no edge | none: the key function ships in the SDK | n/a: the sync is one sequential read | the refused edge is left out and the record and its other edges are kept | the key node id is a pure function of the key, so a replay mints the same node | a key longer than the contract limit is refused like any unusable key | n/a: the row holds no credential | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R005` (the bound tests fail when the edge, the role or the key rule changes) |
| `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R006` | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R006` (an empty sentence or a broken palette color refuses, named by the bound test) | n/a: the bound test reads no external service | n/a: one test process reads the files | n/a: validation refuses before any upload | n/a: the suite reruns identically | n/a: the suite bounds the run | n/a: the test reads the checkout only | n/a: no state persists between releases |
| `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R007` | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R007` (a stale digest refuses before any upload) | n/a: the README holds a plain release URL | n/a: one release cuts per version | n/a: a missing asset fails the release procedure | n/a: cutting the release is idempotent | n/a: the release procedure bounds the run | n/a: only the owner cuts a release | n/a: a removed release fails the embed check |
| `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R008` | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R008` (an empty sentence or a broken palette color refuses, named by the bound test) | n/a: the bound test reads no external service | n/a: one test process reads the files | n/a: validation refuses before any upload | n/a: the suite reruns identically | n/a: the suite bounds the run | n/a: the test reads the checkout only | n/a: no state persists between releases |
| `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R009` | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R009` (a stale digest refuses before any upload) | n/a: the README holds a plain release URL | n/a: one release cuts per version | n/a: a missing asset fails the release procedure | n/a: cutting the release is idempotent | n/a: the release procedure bounds the run | n/a: only the owner cuts a release | n/a: a removed release fails the embed check |
