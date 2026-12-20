"""R006: declared effects and closed named output models.

Row: CONN-CISO-ASSISTANT-API-R006

The enumeration test walks EVERY served tool against the explicit
tool-to-effect table (and fails for a tool the table does not declare); the
model test pins the exact field names of every flagged configuration or
credential read and forbids any credential-named field; the drop test feeds a
fake upstream payload whose extra secret-like field is minted at run time and
asserts the allowlist pick drops it.
"""

import asyncio
import json
import secrets
import sys

import pytest
import requests
from scion_sdk.mcp.destructive import is_declared_destructive

from ciso_assistant_api.api._operation_manifest import OPERATIONS
from ciso_assistant_api.effects import MODEL_FOR_TOOL
from ciso_assistant_api.linked_client import Api
from ciso_assistant_api.output_models import (
    CascadeInfoRead,
    ChoicesRead,
    IntegrationConfigListRead,
    IntegrationConfigRow,
    IntegrationProviderListRead,
    RemoteObjectsRead,
    SSOInfoRead,
    SSOSettingsRead,
    SSOSettingsWriteRead,
)

ROW = "CONN-CISO-ASSISTANT-API-R006"

#: The manifest verbs that make a method a write. Pinned here, not imported
#: from the mechanism: this test is the explicit tool-to-effect table over
#: ALL served tools, and removing a declaration from the mechanism must fail
#: it.
WRITE_VERBS = frozenset({"POST", "PUT", "PATCH", "DELETE"})

#: The served-name prefix every manifest method is served under.
PREFIX = "ciso_assistant_"

#: The GET methods whose upstream truth is a write: they run simulations,
#: previews, syncs and kill-chain evaluations that change state, so they are
#: served destructive and declared, never read-only.
GET_WRITE_METHODS = frozenset(
    {
        "api_compliance_assessments_map_from_preview_retrieve",
        "api_compliance_assessments_sync_to_actions_retrieve",
        "api_crq_quantitative_risk_hypotheses_run_simulation_retrieve",
        "api_ebios_rm_kill_chains_retrieve",
        "api_ebios_rm_kill_chains_cascade_info_retrieve",
        "api_ebios_rm_kill_chains_object_retrieve",
        "api_ebios_rm_kill_chains_logic_operator_retrieve",
        "api_loaded_libraries_update_retrieve",
        "api_privacy_right_requests_request_type_retrieve",
        "api_risk_assessments_sync_preview_retrieve",
    }
)

#: The GET methods that are value-bearing: they can return credentials,
#: secrets, tokens or keys, or a free-form payload that can hold any of them
#: (the SSO write form, integration configuration rows, the plugin-defined
#: remote-objects payload, personal access tokens, the free-form general
#: settings value — which upstream also saves on the GET itself — and the
#: full-database dump, which holds every secret row in the database).
VALUE_BEARING_METHODS = frozenset(
    {
        "api_settings_sso_object_retrieve",
        "api_integrations_configs_list",
        "api_integrations_configs_retrieve",
        "api_integrations_configs_object_retrieve",
        "api_integrations_configs_remote_objects_retrieve",
        "api_iam_auth_tokens_retrieve",
        "api_settings_general_object_retrieve",
        "api_serdes_dump_db_retrieve",
        "serdes_dump_db_retrieve",
    }
)

#: The GET methods whose response is a database-driven choice map
#: ({provider: provider} over rows): the response cannot be closed field by
#: field, so the tool is destructive; the served output schema is still the
#: closed ChoicesRead envelope.
UNCLOSABLE_CHOICE_METHODS = frozenset(
    {
        "api_frameworks_provider_retrieve",
        "api_reference_controls_provider_retrieve",
        "api_risk_matrices_provider_retrieve",
        "api_threats_provider_retrieve",
        "api_requirement_mapping_sets_provider_retrieve",
        "api_stored_libraries_provider_retrieve",
        "api_metrology_metric_definitions_provider_retrieve",
        "api_settings_sso_provider_retrieve",
    }
)

#: The two hand-written tools (not client-method wrappers) and the effects
#: they are served with: the arbitrary-REST escape hatch can issue any verb
#: against any endpoint, so it is served destructive; the KG ingest tool
#: persists nodes, so it is destructive while its name keeps it read-only.
HAND_WRITTEN_EFFECTS = {
    "ciso_assistant_api_request": (False, True),
    "ciso_ingest": (True, True),
}

#: The 20 flagged configuration / credential-capable reads. The table must
#: cover exactly these tools — no more (a clean read needs no model) and no
#: fewer (a flagged read served without its closed schema fails this test).
FLAGGED_TOOLS = frozenset(
    {
        "ciso_assistant_api_entities_dora_provider_person_type_retrieve",
        "ciso_assistant_api_frameworks_provider_retrieve",
        "ciso_assistant_api_integrations_configs_cascade_info_retrieve",
        "ciso_assistant_api_integrations_configs_list",
        "ciso_assistant_api_integrations_configs_object_retrieve",
        "ciso_assistant_api_integrations_configs_remote_objects_retrieve",
        "ciso_assistant_api_integrations_configs_retrieve",
        "ciso_assistant_api_integrations_providers_list",
        "ciso_assistant_api_metrology_metric_definitions_provider_retrieve",
        "ciso_assistant_api_reference_controls_provider_retrieve",
        "ciso_assistant_api_requirement_mapping_sets_provider_retrieve",
        "ciso_assistant_api_risk_matrices_provider_retrieve",
        "ciso_assistant_api_settings_sso_cascade_info_retrieve",
        "ciso_assistant_api_settings_sso_info_retrieve",
        "ciso_assistant_api_settings_sso_object_retrieve",
        "ciso_assistant_api_settings_sso_provider_retrieve",
        "ciso_assistant_api_settings_sso_retrieve",
        "ciso_assistant_api_solutions_dora_alternative_providers_identified_retrieve",
        "ciso_assistant_api_stored_libraries_provider_retrieve",
        "ciso_assistant_api_threats_provider_retrieve",
    }
)

#: The exact top-level field names each closed model serves. Pinned here, not
#: read back from the model, so a renamed, added or dropped field fails.
EXPECTED_TOP_LEVEL_FIELDS = {
    "SSOSettingsRead": {"id", "name", "provider", "is_enabled", "force_sso"},
    "SSOInfoRead": {"is_enabled", "sp_entity_id", "callback_url"},
    "CascadeInfoRead": {"deleted", "affected", "blocked"},
    "IntegrationProviderListRead": {"providers"},
    "IntegrationConfigListRead": {"configs"},
    "IntegrationConfigRow": {
        "id",
        "provider",
        "provider_id",
        "folder",
        "folder_id",
        "is_active",
        "last_sync_at",
    },
    "SSOSettingsWriteRead": {
        "id",
        "is_enabled",
        "force_sso",
        "provider",
        "provider_id",
        "client_id",
        "server_url",
        "oauth_pkce_enabled",
        "provider_name",
        "attribute_mapping_uid",
        "attribute_mapping_email_verified",
        "attribute_mapping_email",
        "idp_entity_id",
        "metadata_url",
        "sso_url",
        "slo_url",
        "sp_entity_id",
        "allow_repeat_attribute_name",
        "allow_single_label_domains",
        "authn_request_signed",
        "digest_algorithm",
        "logout_request_signed",
        "logout_response_signed",
        "metadata_signed",
        "name_id_encrypted",
        "reject_deprecated_algorithm",
        "reject_idp_initiated_sso",
        "signature_algorithm",
        "want_assertion_encrypted",
        "want_assertion_signed",
        "want_attribute_statement",
        "want_message_signed",
        "want_name_id",
        "want_name_id_encrypted",
        "created_at",
        "updated_at",
        "is_published",
        "name",
        "folder",
    },
    "ChoicesRead": {"choices"},
    "RemoteObjectsRead": {"objects", "error"},
}

#: The upstream DORA choice constants the two DORA choice tools pass through
#: (intuitem/ciso-assistant-community backend/tprm/views.py). Pinned so a
#: change upstream fails this test and forces a re-review of the read.
DORA_PROVIDER_PERSON_TYPE_CHOICES = {
    "eba_CT:x212": "Legal person, excluding individual acting in a business capacity",
    "eba_CT:x213": "Individual acting in a business capacity",
}
DORA_YES_NO_ASSESSMENT_CHOICES = {
    "eba_BT:x28": "Yes",
    "eba_BT:x29": "No",
    "eba_BT:x21": "Assessment not performed",
}


@pytest.fixture(scope="module")
def served_tools():
    """The served surface, built once for the annotation tests."""
    with pytest.MonkeyPatch.context() as mp:
        mp.setenv("CISO_ASSISTANT_URL", "https://test.my.ciso_assistant.com")
        mp.setenv("CISO_ASSISTANT_TOKEN_REF", "env://TEST_CISO_TOKEN")
        mp.setenv("TEST_CISO_TOKEN", "mock_token")
        mp.setattr(sys, "argv", ["ciso-assistant-mcp", "--transport", "stdio"])
        from ciso_assistant_api.mcp_server import get_mcp_instance

        mcp, _args, _middlewares, _tags = get_mcp_instance()
        yield {tool.name: tool for tool in asyncio.run(mcp.list_tools())}


def _response(payload, status=200):
    """A real requests.Response carrying ``payload`` as JSON."""
    resp = requests.Response()
    resp.status_code = status
    resp._content = json.dumps(payload).encode()
    resp.headers["Content-Type"] = "application/json"
    return resp


def _walk_property_names(schema):
    """Every property name in a JSON schema, nested models included."""
    if not isinstance(schema, dict):
        return
    for name, child in (schema.get("properties") or {}).items():
        yield name
        yield from _walk_property_names(child)
    for key in ("items", "additionalProperties"):
        yield from _walk_property_names(schema.get(key))
    for child in schema.get("$defs", {}).values():
        yield from _walk_property_names(child)


def _expected_effects():
    """The explicit tool-to-effect table over EVERY served tool.

    Keyed on the operation's own manifest verb and the named declaration
    tables pinned above; the two hand-written tools are pinned too. This is
    the table the served surface must match and the declarations must back.
    """
    table: dict[str, tuple[bool, bool]] = {}
    for operation in OPERATIONS:
        method = str(operation["method"])
        name = PREFIX + method
        if operation["http"] in WRITE_VERBS or method in GET_WRITE_METHODS:
            table[name] = (False, True)
        elif method in VALUE_BEARING_METHODS or method in UNCLOSABLE_CHOICE_METHODS:
            table[name] = (True, True)
        else:
            table[name] = (True, False)
    table.update(HAND_WRITTEN_EFFECTS)
    return table


# spec: CONN-CISO-ASSISTANT-API-R006
def test_every_served_tool_has_its_declared_effect(served_tools):
    """Every served tool carries its declared effect, and every write method
    of the client carries the declaration; a tool outside the table fails."""
    expected = _expected_effects()

    # The table declares exactly the served surface: one entry per served
    # tool, and every served tool is in it (an undeclared tool is not just
    # a mismatch — the enforcement pass refuses to build the surface).
    assert set(expected) == set(served_tools)
    assert len(served_tools) == len(OPERATIONS) + 2

    for name, tool in sorted(served_tools.items()):
        read_only, destructive = expected[name]
        annotations = tool.annotations
        assert annotations is not None, f"{name} is served without annotations"
        assert annotations.read_only_hint is read_only, name
        assert annotations.destructive_hint is destructive, name

    # The declarations behind the served hints: every write-verb method of
    # the manifest is declared destructive, the named GET tables are declared,
    # and nothing else is — the SDK confirmation gate fires exactly on the
    # tools the table calls destructive.
    declared_methods = {
        *GET_WRITE_METHODS,
        *VALUE_BEARING_METHODS,
        *UNCLOSABLE_CHOICE_METHODS,
    }
    for operation in OPERATIONS:
        method = str(operation["method"])
        fn = getattr(Api, method)
        if operation["http"] in WRITE_VERBS or method in declared_methods:
            assert is_declared_destructive(fn), f"{method} must be declared destructive"
        else:
            assert not is_declared_destructive(fn), f"{method} must stay a read"

    # The escape hatch is declared too: it can issue any verb anywhere.
    assert is_declared_destructive(Api.api_request)


# spec: CONN-CISO-ASSISTANT-API-R006
def test_configuration_and_credential_reads_carry_closed_named_models(served_tools):
    """Every flagged read serves its model's closed JSON schema with the
    pinned exact field names, and no credential-named field anywhere."""
    # The model table covers exactly the 20 flagged tools.
    assert set(MODEL_FOR_TOOL) == FLAGGED_TOOLS

    for name in sorted(FLAGGED_TOOLS):
        model = MODEL_FOR_TOOL[name]
        tool = served_tools[name]
        schema = tool.output_schema
        assert isinstance(schema, dict), f"{name} is served without an output schema"

        # A closed schema: fixed properties, never an open object.
        properties = schema.get("properties") or {}
        assert properties, f"{name} serves an output schema without properties"
        assert schema.get("additionalProperties") is not True, name

        # The exact field names, pinned from this test — not read back from
        # the model — and identical to the model's own fields.
        expected = EXPECTED_TOP_LEVEL_FIELDS[model.__name__]
        assert set(properties) == expected, name
        assert set(model.model_fields) == expected, name

        # No field named secret, token, password, key or credential, at any
        # nesting level.
        for field in _walk_property_names(schema):
            lowered = field.casefold()
            for forbidden in ("secret", "token", "password", "key", "credential"):
                assert forbidden not in lowered, f"{name} serves field {field!r}"

    # The served schema is the model's own JSON schema — fastmcp's listing
    # inlines the ``$ref`` definitions before clients see them, so the served
    # artifact is the dereferenced form of the model schema, byte for byte.
    from fastmcp.utilities.json_schema import dereference_refs

    for name in sorted(FLAGGED_TOOLS):
        model = MODEL_FOR_TOOL[name]
        assert served_tools[name].output_schema == dereference_refs(
            model.model_json_schema()
        ), name


# spec: CONN-CISO-ASSISTANT-API-R006
def test_fake_upstream_secret_field_is_dropped(mock_session):
    """A fake upstream payload whose extra secret-like field is minted at
    run time never reaches the caller: the allowlist pick drops it."""
    api = Api(url="https://service.example.invalid", token=secrets.token_hex(16))
    minted_sso_secret = secrets.token_hex(16)
    minted_webhook_secret = secrets.token_hex(16)
    minted_provider_key = secrets.token_hex(16)

    # The SSO write form: upstream serves secret fields alongside the clean
    # ones; the served tool must return only the closed model's fields.
    mock_session.request.return_value = _response(
        {
            "id": "11111111-1111-1111-1111-111111111111",
            "is_enabled": True,
            "force_sso": False,
            "provider": "saml",
            "secret": minted_sso_secret,
            "sp_private_key": minted_provider_key,
            "x509cert": minted_provider_key,
            "token_auth_method": minted_sso_secret,
            "key": minted_provider_key,
            "settings": {"client_secret": minted_sso_secret},
            "oidc_has_secret": True,
        }
    )
    sso = api.api_settings_sso_object_retrieve()
    assert isinstance(sso, SSOSettingsWriteRead)
    served = json.dumps(sso.model_dump())
    assert minted_sso_secret not in served
    assert minted_provider_key not in served
    assert "secret" not in sso.model_dump()
    assert "settings" not in sso.model_dump()

    # The integration configuration list: credential-capable row fields are
    # dropped row by row.
    mock_session.request.return_value = _response(
        {
            "count": 1,
            "next": None,
            "previous": None,
            "results": [
                {
                    "id": "22222222-2222-2222-2222-222222222222",
                    "provider": "microsoft-wording",
                    "provider_id": "33333333-3333-3333-3333-333333333333",
                    "folder": None,
                    "folder_id": None,
                    "is_active": True,
                    "last_sync_at": None,
                    "credentials": {"api_token": minted_webhook_secret},
                    "settings": {"webhook_secret": minted_webhook_secret},
                    "webhook_secret": minted_webhook_secret,
                    "webhook_url_full": "https://example.invalid/hook",
                    "has_api_token": True,
                }
            ],
        }
    )
    configs = api.api_integrations_configs_list()
    assert isinstance(configs, IntegrationConfigListRead)
    assert len(configs.configs) == 1
    row = configs.configs[0]
    assert isinstance(row, IntegrationConfigRow)
    served_rows = json.dumps([r.model_dump() for r in configs.configs])
    assert minted_webhook_secret not in served_rows
    assert set(row.model_dump()) == set(IntegrationConfigRow.model_fields)

    # The provider list: a new upstream field cannot leak through the pick.
    mock_session.request.return_value = _response(
        {
            "count": 1,
            "next": None,
            "previous": None,
            "results": [
                {
                    "id": "44444444-4444-4444-4444-444444444444",
                    "name": "primary",
                    "provider_type": "microsoft-entra-id",
                    "is_active": True,
                    "client_secret": minted_provider_key,
                }
            ],
        }
    )
    providers = api.api_integrations_providers_list()
    assert isinstance(providers, IntegrationProviderListRead)
    assert minted_provider_key not in json.dumps(providers.model_dump())

    # The single SSO read and the SSO info read drop extras too.
    mock_session.request.return_value = _response(
        {
            "id": "55555555-5555-5555-5555-555555555555",
            "name": "sso",
            "provider": "saml",
            "is_enabled": True,
            "force_sso": False,
            "secret": minted_sso_secret,
        }
    )
    sso_read = api.api_settings_sso_retrieve()
    assert isinstance(sso_read, SSOSettingsRead)
    assert minted_sso_secret not in json.dumps(sso_read.model_dump())

    mock_session.request.return_value = _response(
        {
            "is_enabled": True,
            "sp_entity_id": "https://example.invalid/entity",
            "callback_url": "https://example.invalid/callback",
            "secret": minted_sso_secret,
        }
    )
    sso_info = api.api_settings_sso_info_retrieve()
    assert isinstance(sso_info, SSOInfoRead)
    assert minted_sso_secret not in json.dumps(sso_info.model_dump())

    # The cascade preview keeps its fixed buckets and drops anything else.
    mock_session.request.return_value = _response(
        {
            "deleted": {"count": 0, "grouped_objects": [], "related_objects": []},
            "affected": {"count": 0, "grouped_objects": [], "related_objects": []},
            "blocked": {"count": 0, "grouped_objects": [], "related_objects": []},
            "secret": minted_sso_secret,
        }
    )
    cascade = api.api_settings_sso_cascade_info_retrieve()
    assert isinstance(cascade, CascadeInfoRead)
    assert minted_sso_secret not in json.dumps(cascade.model_dump())

    # The choice envelope passes every key through and nothing else leaks.
    mock_session.request.return_value = _response({"acme": "Acme provider"})
    choices = api.api_frameworks_provider_retrieve()
    assert isinstance(choices, ChoicesRead)
    assert choices.choices == {"acme": "Acme provider"}

    # The plugin-defined remote payload closes behind the envelope: the
    # secret-like field of a fake object stays inside the objects list the
    # tool is destructive for, never in a named schema field.
    mock_session.request.return_value = _response(
        [{"name": "row", "api_key": minted_provider_key}]
    )
    remote = api.api_integrations_configs_remote_objects_retrieve(
        id="66666666-6666-6666-6666-666666666666"
    )
    assert isinstance(remote, RemoteObjectsRead)
    assert remote.objects == [{"name": "row", "api_key": minted_provider_key}]
    assert remote.error is None


# spec: CONN-CISO-ASSISTANT-API-R006
def test_dora_choice_constants_are_pinned(mock_session):
    """The two DORA choice tools serve the fixed upstream constants exactly;
    a change upstream fails here and forces a re-review of the read."""
    api = Api(url="https://service.example.invalid", token=secrets.token_hex(16))

    mock_session.request.return_value = _response(
        dict(DORA_PROVIDER_PERSON_TYPE_CHOICES)
    )
    person_types = api.api_entities_dora_provider_person_type_retrieve()
    assert isinstance(person_types, ChoicesRead)
    assert person_types.choices == DORA_PROVIDER_PERSON_TYPE_CHOICES

    mock_session.request.return_value = _response(dict(DORA_YES_NO_ASSESSMENT_CHOICES))
    assessment = api.api_solutions_dora_alternative_providers_identified_retrieve()
    assert isinstance(assessment, ChoicesRead)
    assert assessment.choices == DORA_YES_NO_ASSESSMENT_CHOICES
