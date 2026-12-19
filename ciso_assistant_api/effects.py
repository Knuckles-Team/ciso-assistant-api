#!/usr/bin/python
"""The one declared effect mechanism for the served surface.

Row: CONN-CISO-ASSISTANT-API-R006

One module declares every served tool's effect, and nothing else does:

* at import time (wired through ``ciso_assistant_api/__init__.py``) a
  verb-keyed loop applies ``scion_sdk.mcp.destructive.destructive_operation``
  to every Api method whose own operation-manifest HTTP verb is POST, PUT,
  PATCH or DELETE — keyed on the manifest verb, never on the tool name — plus
  the explicit declaration tables below for the GET methods whose truth is a
  write or a value-bearing read, and the arbitrary-REST escape hatch;
* at the tail of ``register_server_surface`` (and nowhere else)
  :func:`enforce_served_effects` enforces the explicit tool-to-effect table
  :func:`served_effects` over every served tool: writes and value-bearing
  tools are served ``destructiveHint`` true, provably clean reads are served
  ``readOnlyHint`` true, and the flagged configuration/credential reads are
  served the JSON schema of their named allowlist model from
  ``output_models.py``.

The SDK derives served annotations from the HTTP verb alone (a GET is served
read-only even when declared destructive), so the enforcement pass is what
makes the served hints truthful; the declarations are what make the SDK
runtime ask the live caller to confirm before a destructive or value-bearing
call. A served tool that is not in the table fails the build loudly.
"""

from __future__ import annotations

from typing import Any, NamedTuple

from mcp.types import ToolAnnotations
from scion_sdk.mcp.destructive import destructive_operation
from scion_sdk.mcp.tool_surface import registered_tools

from ciso_assistant_api.api._operation_manifest import OPERATIONS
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

__all__ = [
    "GET_WRITE_METHODS",
    "MODEL_FOR_TOOL",
    "UNCLOSABLE_CHOICE_METHODS",
    "VALUE_BEARING_GET_METHODS",
    "WRITE_VERBS",
    "ServedEffect",
    "declare_destructive_operations",
    "enforce_served_effects",
    "served_effects",
]

#: The manifest verbs that make a method a write.
WRITE_VERBS = frozenset({"POST", "PUT", "PATCH", "DELETE"})

#: The served-tool prefix every manifest method is served under.
PREFIX = "ciso_assistant_"

# Row: CONN-CISO-ASSISTANT-API-R006
# The GET methods whose upstream truth is a write: they run simulations,
# previews, syncs and kill-chain evaluations that change state, so they are
# served destructive and declared, never read-only.
GET_WRITE_METHODS = (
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
)

# Row: CONN-CISO-ASSISTANT-API-R006
# The GET methods that are value-bearing: they can return credentials,
# secrets, tokens or keys, or a free-form payload that can hold any of them
# (the SSO write form, integration configuration rows, the plugin-defined
# remote-objects payload, personal access tokens, the free-form general
# settings value — which upstream also saves on the GET itself — and the
# full-database dump, which holds every secret row in the database).
VALUE_BEARING_GET_METHODS = (
    "api_settings_sso_object_retrieve",
    "api_integrations_configs_list",
    "api_integrations_configs_retrieve",
    "api_integrations_configs_object_retrieve",
    "api_integrations_configs_remote_objects_retrieve",
    "api_iam_auth_tokens_retrieve",
    "api_settings_general_object_retrieve",
    "api_serdes_dump_db_retrieve",
    "serdes_dump_db_retrieve",
)

# Row: CONN-CISO-ASSISTANT-API-R006
# The GET methods whose response is a database-driven choice map
# ({provider: provider} over rows): the response cannot be closed field by
# field, so under the no-exceptions rule the tool is destructive; the served
# output schema is still the closed ChoicesRead envelope.
UNCLOSABLE_CHOICE_METHODS = (
    "api_frameworks_provider_retrieve",
    "api_reference_controls_provider_retrieve",
    "api_risk_matrices_provider_retrieve",
    "api_threats_provider_retrieve",
    "api_requirement_mapping_sets_provider_retrieve",
    "api_stored_libraries_provider_retrieve",
    "api_metrology_metric_definitions_provider_retrieve",
    "api_settings_sso_provider_retrieve",
)

# Row: CONN-CISO-ASSISTANT-API-R006
# The two hand-written tools that are not client-method wrappers. The
# arbitrary-REST escape hatch can issue any verb against any endpoint: it is
# served destructive, and its client method (ApiClientBase.api_request)
# carries the declaration. The KG ingest tool persists nodes: the checker's
# name vocabulary classes it a read, so it is served read-only (the pinned
# truth) and destructive at the same time — the honest pair for a tool whose
# name under-describes it.
HAND_WRITTEN_EFFECTS = {
    "ciso_assistant_api_request": (False, True),
    "ciso_ingest": (True, True),
}

# Row: CONN-CISO-ASSISTANT-API-R006
# The flagged configuration/credential-capable reads and the models their
# served methods return. Every entry is an allowlist pick in
# output_models.py; a tool absent from this table is served without a model
# schema on purpose (its method returns the plain client payload).
MODEL_FOR_TOOL = {
    "ciso_assistant_api_settings_sso_retrieve": SSOSettingsRead,
    "ciso_assistant_api_settings_sso_info_retrieve": SSOInfoRead,
    "ciso_assistant_api_settings_sso_cascade_info_retrieve": CascadeInfoRead,
    "ciso_assistant_api_integrations_configs_cascade_info_retrieve": CascadeInfoRead,
    "ciso_assistant_api_integrations_providers_list": IntegrationProviderListRead,
    "ciso_assistant_api_entities_dora_provider_person_type_retrieve": ChoicesRead,
    "ciso_assistant_api_solutions_dora_alternative_providers_identified_retrieve": (
        ChoicesRead
    ),
    "ciso_assistant_api_integrations_configs_list": IntegrationConfigListRead,
    "ciso_assistant_api_integrations_configs_retrieve": IntegrationConfigRow,
    "ciso_assistant_api_integrations_configs_object_retrieve": IntegrationConfigRow,
    "ciso_assistant_api_settings_sso_object_retrieve": SSOSettingsWriteRead,
    "ciso_assistant_api_frameworks_provider_retrieve": ChoicesRead,
    "ciso_assistant_api_reference_controls_provider_retrieve": ChoicesRead,
    "ciso_assistant_api_risk_matrices_provider_retrieve": ChoicesRead,
    "ciso_assistant_api_threats_provider_retrieve": ChoicesRead,
    "ciso_assistant_api_requirement_mapping_sets_provider_retrieve": ChoicesRead,
    "ciso_assistant_api_stored_libraries_provider_retrieve": ChoicesRead,
    "ciso_assistant_api_metrology_metric_definitions_provider_retrieve": ChoicesRead,
    "ciso_assistant_api_settings_sso_provider_retrieve": ChoicesRead,
    "ciso_assistant_api_integrations_configs_remote_objects_retrieve": (
        RemoteObjectsRead
    ),
}


class ServedEffect(NamedTuple):
    """The served effect of one tool: ``(read_only_hint, destructive_hint)``."""

    read_only: bool
    destructive: bool


def _served_name(method: str) -> str:
    return PREFIX + method


def served_effects() -> dict[str, ServedEffect]:
    """The explicit tool-to-effect table over EVERY served tool.

    One entry per manifest operation, keyed on the operation's own HTTP verb
    and the named declaration tables, plus the two hand-written tools. A
    served tool outside this table is undeclared and fails the enforcement
    pass.
    """
    table: dict[str, ServedEffect] = {}
    for operation in OPERATIONS:
        method = str(operation["method"])
        if operation["http"] in WRITE_VERBS:
            effect = ServedEffect(read_only=False, destructive=True)
        elif method in GET_WRITE_METHODS:
            effect = ServedEffect(read_only=False, destructive=True)
        elif method in VALUE_BEARING_GET_METHODS or method in UNCLOSABLE_CHOICE_METHODS:
            effect = ServedEffect(read_only=True, destructive=True)
        else:
            effect = ServedEffect(read_only=True, destructive=False)
        table[_served_name(method)] = effect
    for name, (read_only, destructive) in HAND_WRITTEN_EFFECTS.items():
        table[name] = ServedEffect(read_only=read_only, destructive=destructive)
    return table


def declare_destructive_operations(client_cls: type) -> None:
    """Declare every write and value-bearing method of ``client_cls``.

    The verb-keyed loop never looks at a name: a method is declared because
    its own manifest entry says POST, PUT, PATCH or DELETE. The named tables
    add the GET methods whose truth is a write or a value-bearing read, and
    the escape hatch's client method.
    """
    for operation in OPERATIONS:
        if operation["http"] not in WRITE_VERBS:
            continue
        method = str(operation["method"])
        fn = getattr(client_cls, method, None)
        if fn is None:
            raise ValueError(
                f"manifest method {method!r} ({operation['http']}) is not "
                f"served on {client_cls.__name__}"
            )
        destructive_operation(fn)
    for method in (
        *GET_WRITE_METHODS,
        *VALUE_BEARING_GET_METHODS,
        *UNCLOSABLE_CHOICE_METHODS,
    ):
        fn = getattr(client_cls, method, None)
        if fn is None:
            raise ValueError(
                f"declared method {method!r} is not served on {client_cls.__name__}"
            )
        destructive_operation(fn)
    # The arbitrary-REST escape hatch: its client method is base
    # infrastructure, so the verb loop above never sees it.
    api_request = getattr(client_cls, "api_request", None)
    if api_request is None:
        raise ValueError("ApiClientBase.api_request is missing")
    destructive_operation(api_request)


def _declare_served_overrides() -> None:
    """Declare the served client's hand-written model overrides too.

    The SDK computes the per-call confirmation gate from the registered
    function, and the served client overrides the flagged methods to return
    the closed models; every override that belongs to a declared method must
    carry the declaration itself, or the gate would vanish on the override.
    """
    from ciso_assistant_api.linked_client import Api as ServedApi

    declared = (
        *GET_WRITE_METHODS,
        *VALUE_BEARING_GET_METHODS,
        *UNCLOSABLE_CHOICE_METHODS,
    )
    for method in declared:
        fn = ServedApi.__dict__.get(method)
        if fn is not None:
            destructive_operation(fn)


def _declare_at_import() -> None:
    """Apply the declarations to the generated and served clients at import."""
    from ciso_assistant_api.api_client import Api as GeneratedApi

    declare_destructive_operations(GeneratedApi)
    _declare_served_overrides()


def enforce_served_effects(mcp: Any) -> dict[str, ServedEffect]:
    """Enforce the tool-to-effect table over every served tool.

    Called once, at the tail of ``register_server_surface``. For every served
    tool it sets the served annotations from the table (a GET the SDK would
    serve read-only can still be served destructive when its truth is a
    write or a value-bearing read) and serves the named closed model's JSON
    schema for every flagged configuration/credential read. An undeclared
    served tool raises: the surface never ships a tool without an effect.
    """
    effects = served_effects()
    tools = registered_tools(mcp)
    undeclared = sorted(set(tools) - set(effects))
    if undeclared:
        raise ValueError(
            "served tools without a declared effect (R006): " + ", ".join(undeclared)
        )
    for name, tool in tools.items():
        effect = effects[name]
        current = tool.annotations
        tool.annotations = ToolAnnotations(
            title=current.title if current is not None else None,
            read_only_hint=effect.read_only,
            destructive_hint=effect.destructive,
            idempotent_hint=current.idempotent_hint if current is not None else None,
            open_world_hint=True,
        )
        model = MODEL_FOR_TOOL.get(name)
        if model is not None:
            tool.output_schema = model.model_json_schema()
    return effects


# The declarations land at import time, before any surface is served.
_declare_at_import()
