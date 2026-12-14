"""Compliance assessments anchor the control evidence link (CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R005)."""

from __future__ import annotations

import pytest
from tests.link_sync_support import served_edges, sync_records
from scion_sdk.ingest import load_declaration
from scion_sdk.links.contracts import declaration_problem

from ciso_assistant_api.ciso_assistant_models import Response
from ciso_assistant_api.link_keys import with_control_key, with_control_keys
from ciso_assistant_api.linked_client import Api

SOURCE = "ciso-compliance-assessments"
CONTRACT = "control-evidence-link"
ASSESSMENT = {
    "id": "a1",
    "name": "ISO audit",
    "ref_id": "A.5.1",
    "framework": {"id": "f1", "str": "ISO 27001"},
}


@pytest.mark.spec("CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R005")
def test_the_assessment_source_declares_one_anchor_edge_the_contract_accepts() -> None:
    source = load_declaration("ciso_assistant_api").source(SOURCE)
    (edge,) = source.edges
    assert (edge.contract, edge.role, edge.relationship, edge.target_field) == (
        CONTRACT,
        "anchor",
        "hasLinkKey",
        "controlKey",
    )
    assert (
        declaration_problem(
            edge.contract, edge.role, source.record_type, edge.relationship
        )
        is None
    )


@pytest.mark.spec("CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R005")
def test_an_assessment_carries_its_framework_slug_and_reference() -> None:
    assert with_control_key(ASSESSMENT)["controlKey"] == "iso-27001:A.5.1"
    no_reference = {"id": "a2", "framework": {"str": "ISO 27001"}}
    assert with_control_key(no_reference) == no_reference
    no_framework = {"id": "a3", "ref_id": "A.5.1"}
    assert with_control_keys([no_framework]) == [no_framework]
    assert with_control_keys({"status": "ok"}) == {"status": "ok"}


@pytest.mark.spec("CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R005")
def test_the_assessment_list_call_adds_the_control_key(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(
        "ciso_assistant_api.api.api_client_compliance.CisoAssistantCompliance.api_compliance_assessments_list",
        lambda self, **kwargs: Response(data=[ASSESSMENT]),
    )
    response = Api.api_compliance_assessments_list(object.__new__(Api))
    assert response.data[0]["controlKey"] == "iso-27001:A.5.1"


@pytest.mark.spec("CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R005")
async def test_assessments_of_one_control_share_the_control_key_node() -> None:
    twin = {**ASSESSMENT, "id": "a2", "ref_id": " A.5.1 "}
    records = [with_control_key(ASSESSMENT), with_control_key(twin)]
    report, entities, relationships = await sync_records(
        "ciso_assistant_api", SOURCE, records
    )
    assert report.state == "completed" and report.link_refusals == 0
    node = "linkkey:control-evidence-link:control:iso-27001:A.5.1"
    assert {(r.source.id, r.relationship, r.target) for r in relationships} == {
        ("a1", "hasLinkKey", node),
        ("a2", "hasLinkKey", node),
    }
    (minted,) = [e for e in entities if e.node_type == "LinkKey"]
    assert minted.properties == {
        "contract": CONTRACT,
        "key": "control:iso-27001:A.5.1",
    }


@pytest.mark.spec("CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R005")
async def test_an_unusable_control_reference_refuses_its_edge_not_the_run() -> None:
    bad = with_control_key({**ASSESSMENT, "id": "a9", "ref_id": "??"})
    report, _entities, relationships = await sync_records(
        "ciso_assistant_api", SOURCE, [bad, with_control_key(ASSESSMENT)]
    )
    assert report.state == "completed" and report.submitted == 2
    assert report.link_refusals == 1
    (sample,) = report.link_refusal_samples
    assert (sample.record_id, sample.code, sample.contract) == (
        "a9",
        "LINK_KEY_INVALID",
        CONTRACT,
    )
    assert {r.source.id for r in relationships} == {"a1"}


@pytest.mark.spec("CONN-CISO-ASSISTANT-API-CONNECTOR-CONTENT-R005")
async def test_the_served_resources_declaration_carries_the_edge() -> None:
    (edge,) = await served_edges("ciso_assistant_api", SOURCE)
    assert (edge.contract, edge.role, edge.relationship) == (
        CONTRACT,
        "anchor",
        "hasLinkKey",
    )
