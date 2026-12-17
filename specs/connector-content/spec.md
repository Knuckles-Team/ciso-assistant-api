# CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT — The connector serves its packaged content

Part: conn.security.ciso-assistant-api — ciso-assistant-api

Owner: ciso-assistant-api. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R071`, `SCION-CONNECTOR-CONTROL-R073`.

## Purpose and user stories

The `ciso-assistant-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

## Why a new spec

The specs of this repository were read; none owns this capability. This spec states it for this connector only.

## Scope and interfaces

In scope: the rows of [requirements.md](requirements.md). Out of scope: the SDK modules and the engine, which own the shared capabilities.

## Cross-connector use cases

### CQ-1 — Which incidents and privacy issues evidence a control that is assessed?

Classes: `Audit` and the compliance assessment here, `Incident` from `servicenow-api`, `ComplianceIssue` from `onetrust-api`.

- Join keys: the control key `control:<framework>:<reference>` of the `control-evidence-link` contract.
- OWL: the anchor edge `hasLinkKey` and the reference edge `evidencesControl` of the evidencing connector meet at one key node; the engine derives `evidencesControl` over it, and every range is a declared core class.
- SHACL: a key node carries one `contract` and one `key`; an assessment carries at most one control key.
- UQL: match each assessment's key node and return the incidents and issues that reference it.

### CQ-2 — Which statute provisions does an assessed control cite?

Classes: the compliance assessment here, `Provision` from `global-law-connector`, `Inventory` from `onetrust-api`.

- Join keys: the control key `control:<framework>:<reference>`.
- OWL: `hasLinkKey` on the assessment and the reference edge on the provision meet at one key node.
- SHACL: a reference has no whitespace and starts with a letter or digit.
- UQL: match the key node and return the provisions with the assessments that cite them.

### CQ-3 — Which assessed controls have no evidence?

Classes: the compliance assessment here, `Incident` from `servicenow-api`, `DataSubject` from `onetrust-api`.

- Join keys: the control key `control:<framework>:<reference>`.
- OWL: the absence of a reference edge on a key node that an assessment anchors is the answer.
- SHACL: every assessment with a framework and a reference has one key node.
- UQL: match assessment key nodes with no evidence reference and return the framework and reference.

## User Scenarios & Testing

### User Story 1 - The connector serves its packaged content (Priority: P1)

The `ciso-assistant-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

**Acceptance Scenarios**:

1. **Given** the connector is configured, **When** the behaviour of row `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R001` (default content) is exercised, **Then** `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Test: `tests/test_default_content_surfaces.py::test_default_content_surfaces`.
2. **Given** the connector is configured, **When** the behaviour of row `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R002` (declare access contracts for the competency reads of ciso-assistant-api) is exercised, **Then** declare access contracts for the competency reads of ciso-assistant-api.
3. **Given** the connector is configured, **When** the behaviour of row `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R003` (pack extends only the core ontology) is exercised, **Then** no core class or property is redeclared and no retired IRI base remains. Test: `tests/test_pack_extends_core.py::test_pack_declares_no_core_term`.

### Edge Cases

- If `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R001` is not met, its proving test fails: default content.
- If `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R002` is not met, its proving test fails: declare access contracts for the competency reads of ciso-assistant-api.
- If `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R003` is not met, its proving test fails: pack extends only the core ontology.

## Requirements

- **FR-001**: Default content. Rows: `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R001`.
- **FR-002**: Declare access contracts for the competency reads of ciso-assistant-api. Rows: `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R002`.
- **FR-003**: Pack extends only the core ontology. Rows: `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R003`.
- **FR-004**: Compliance Librarian agent: maintain framework libraries, mappings and security findings. Rows: `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R006`.
- **FR-005**: Grc Administrator agent: administer users, settings, integrations, governance, tasks and analytics. Rows: `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R007`.
- **FR-006**: CISO Assistant operator agent. Rows: `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R008`.
- **FR-007**: Privacy Officer agent: track processing activities, data subject requests and third-party risk. Rows: `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R009`.
- **FR-008**: Risk Quantification Analyst agent. Rows: `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R010`.
- **FR-009**: CISO Assistant GRC specialist agent. Rows: `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R011`.

## Success Criteria

- **SC-001**: `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Rows: `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R001`.
- **SC-002**: Declare access contracts for the competency reads of ciso-assistant-api. Rows: `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R002`.
- **SC-003**: No pack term redeclares a core term and no retired IRI base remains. Rows: `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R003`.
- **SC-004**: The prompt `ciso-assistant-compliance-librarian` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R006`.
- **SC-005**: The prompt `ciso-assistant-grc-administrator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R007`.
- **SC-006**: The prompt `ciso-assistant-mcp-operator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R008`.
- **SC-007**: The prompt `ciso-assistant-privacy-officer` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R009`.
- **SC-008**: The prompt `ciso-assistant-risk-quantification-analyst` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R010`.
- **SC-009**: The prompt `grc_specialist` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R011`.

## Assumptions

- The external system is reachable with operator-supplied credentials.
- The SDK and engine contracts the rows cite are at the floors declared in `pyproject.toml`.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R001` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |
| FR-002 | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R002` | [plan.md](plan.md) | T-002 | [test-spec.md](test-spec.md) |
| FR-003 | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R003` | [plan.md](plan.md) | T-002 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R006` | [plan.md](plan.md) | T-003 | [test-spec.md](test-spec.md) |
| FR-005 | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R007` | [plan.md](plan.md) | T-004 | [test-spec.md](test-spec.md) |
| FR-006 | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R008` | [plan.md](plan.md) | T-005 | [test-spec.md](test-spec.md) |
| FR-007 | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R009` | [plan.md](plan.md) | T-006 | [test-spec.md](test-spec.md) |
| FR-008 | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R010` | [plan.md](plan.md) | T-007 | [test-spec.md](test-spec.md) |
| FR-009 | `CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R011` | [plan.md](plan.md) | T-008 | [test-spec.md](test-spec.md) |
