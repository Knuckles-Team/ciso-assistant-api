#!/usr/bin/python
"""Closed named output models for the configuration/credential-capable reads.

Row: CONN-CISO-ASSISTANT-API-R006

Every model here has FIXED fields built by ALLOWLIST picks: a served method
copies only the fields it names out of the upstream payload, so a new upstream
field — secret-like or not — can never leak through a denylist gap. A tool
whose upstream response cannot be closed faithfully is NOT modelled here; it
is served destructive instead (see ``effects.py``), because a dropped field a
consumer needs makes the tool destructive, with no exceptions.

The field sets are pinned from the vendored OpenAPI component schemas
(``ciso_assistant_api/specs/ciso_assistant.json``) and the upstream views of
intuitem/ciso-assistant-community; the drop test in ``tests/test_tool_effects.py``
asserts a secret-like field minted at run time never reaches a caller.
"""

from typing import Any

from pydantic import BaseModel, ConfigDict, Field

__all__ = [
    "CascadeBucket",
    "CascadeGroup",
    "CascadeInfoRead",
    "CascadeObject",
    "CascadeObjectRef",
    "ChoicesRead",
    "IntegrationConfigListRead",
    "IntegrationConfigRow",
    "IntegrationProviderListRead",
    "IntegrationProviderRow",
    "RemoteObjectsRead",
    "SSOInfoRead",
    "SSOSettingsRead",
    "SSOSettingsWriteRead",
]


class SSOSettingsRead(BaseModel):
    """The single SSO settings row as the read serializer serves it.

    Upstream GET /api/settings/sso/ returns the one object with the
    unauthorized-related secret fields masked; this model names the five
    fixed fields of that read representation and nothing else.
    """

    id: str | None = None
    name: str | None = None
    provider: str | None = None
    is_enabled: bool | None = None
    force_sso: bool | None = None


class SSOInfoRead(BaseModel):
    """GET /api/settings/sso/info/ — the SSO status the login page needs.

    Upstream ``get_sso_info`` returns exactly three fixed fields: whether SSO
    is enabled, the service-provider entity id, and the callback URL. The
    entity id and the URL are public identifiers, not secrets.
    """

    is_enabled: bool | None = None
    sp_entity_id: str | None = None
    callback_url: str | None = None


class CascadeObject(BaseModel):
    """One object inside a cascade bucket's grouped list."""

    id: str | None = None
    name: str | None = None


class CascadeObjectRef(BaseModel):
    """One flattened related object of a cascade bucket."""

    model_config = ConfigDict(protected_namespaces=())

    model: str | None = None
    name: str | None = None
    id: str | None = None


class CascadeGroup(BaseModel):
    """One model group of a cascade bucket."""

    model_config = ConfigDict(protected_namespaces=())

    model: str | None = None
    verbose_name: str | None = None
    objects: list[CascadeObject] = Field(default_factory=list)


class CascadeBucket(BaseModel):
    """One deletion-cascade bucket (deleted / affected / blocked).

    Upstream ``cascade_info`` builds exactly these five fixed keys per bucket;
    the three buckets of the payload are named fields of ``CascadeInfoRead``.
    """

    count: int | None = None
    grouped_objects: list[CascadeGroup] = Field(default_factory=list)
    related_objects: list[CascadeObjectRef] = Field(default_factory=list)
    message: str | None = None
    level: str | None = None


class CascadeInfoRead(BaseModel):
    """GET .../cascade-info/ — the fixed three-bucket deletion preview."""

    deleted: CascadeBucket = Field(default_factory=CascadeBucket)
    affected: CascadeBucket = Field(default_factory=CascadeBucket)
    blocked: CascadeBucket = Field(default_factory=CascadeBucket)


class IntegrationProviderRow(BaseModel):
    """One integration provider row — the clean read representation.

    Upstream ``IntegrationProvider`` carries exactly id, name, provider_type
    and is_active; nothing credential-capable is reachable from it.
    """

    id: str | None = None
    name: str | None = None
    provider_type: str | None = None
    is_active: bool | None = None


class IntegrationProviderListRead(BaseModel):
    """GET /api/integrations/providers/ — the paginated provider list.

    The client follows the DRF ``next`` links and flattens the pages, so the
    served tool returns this closed envelope of provider rows.
    """

    providers: list[IntegrationProviderRow] = Field(default_factory=list)


class IntegrationConfigRow(BaseModel):
    """One integration configuration row — the clean subset.

    Upstream ``IntegrationConfiguration`` also carries ``credentials`` and
    ``settings`` (free-form dicts that can hold any secret a provider needs),
    ``webhook_url_full``, ``has_api_token``, ``has_webhook_secret`` and
    ``webhook_secret``. The row model names the seven operational fields and
    drops the credential-capable ones; the tool that serves it is destructive
    because the upstream response cannot be closed without dropping data.
    """

    id: str | None = None
    provider: str | None = None
    provider_id: str | None = None
    folder: str | None = None
    folder_id: str | None = None
    is_active: bool | None = None
    last_sync_at: str | None = None


class IntegrationConfigListRead(BaseModel):
    """GET /api/integrations/configs/ — the paginated configuration list.

    The client flattens the DRF pages into one list; this closed envelope
    names every row with the clean ``IntegrationConfigRow`` fields.
    """

    configs: list[IntegrationConfigRow] = Field(default_factory=list)


class SSOSettingsWriteRead(BaseModel):
    """GET /api/settings/sso/object/ — the SSO write form, secrets dropped.

    Upstream serves the full ``SSOSettingsWriteSerializer`` payload here,
    including ``secret``, ``sp_private_key``, ``x509cert``, ``sp_x509cert``,
    ``key``, ``token_auth_method``, the free-form ``settings`` dict and the
    ``oidc_has_secret`` / ``saml_has_sp_private_key`` existence flags. This
    model allowlist-picks the remaining fixed fields; the tool stays
    destructive because the upstream response itself cannot be closed.
    """

    id: str | None = None
    is_enabled: bool | None = None
    force_sso: bool | None = None
    provider: str | None = None
    provider_id: str | None = None
    client_id: str | None = None
    server_url: str | None = None
    oauth_pkce_enabled: bool | None = None
    provider_name: str | None = None
    attribute_mapping_uid: str | None = None
    attribute_mapping_email_verified: str | None = None
    attribute_mapping_email: str | None = None
    idp_entity_id: str | None = None
    metadata_url: str | None = None
    sso_url: str | None = None
    slo_url: str | None = None
    sp_entity_id: str | None = None
    allow_repeat_attribute_name: bool | None = None
    allow_single_label_domains: bool | None = None
    authn_request_signed: bool | None = None
    digest_algorithm: str | None = None
    logout_request_signed: bool | None = None
    logout_response_signed: bool | None = None
    metadata_signed: bool | None = None
    name_id_encrypted: bool | None = None
    reject_deprecated_algorithm: bool | None = None
    reject_idp_initiated_sso: bool | None = None
    signature_algorithm: str | None = None
    want_assertion_encrypted: bool | None = None
    want_assertion_signed: bool | None = None
    want_attribute_statement: bool | None = None
    want_message_signed: bool | None = None
    want_name_id: bool | None = None
    want_name_id_encrypted: bool | None = None
    created_at: str | None = None
    updated_at: str | None = None
    is_published: bool | None = None
    name: str | None = None
    folder: str | None = None


class ChoicesRead(BaseModel):
    """The closed envelope for a choice map.

    Ten served tools answer with a ``{key: label}`` map whose keys come from
    Django/allauth registries or from database rows. The map's CONTENT is
    data, not schema: this model closes the output (one fixed field, typed
    values, nothing else can leak) while passing every key through unchanged.
    The tools whose keys are database-driven cannot be closed field-by-field
    and are served destructive; the two whose keys are fixed upstream
    constants are proven clean and stay reads, with the test pinning the exact
    contents.
    """

    choices: dict[str, str] = Field(default_factory=dict)


class RemoteObjectsRead(BaseModel):
    """The closed envelope for the plugin-defined remote-objects payload.

    ``list_remote_objects`` is an abstract upstream method: every integration
    provider returns its own ``list[dict]`` (plus error dicts). The payload
    can hold anything a remote system exposes, credential-capable included,
    so the response cannot be closed and the tool is served destructive; this
    envelope only closes the OUTPUT SCHEMA (two fixed fields).
    """

    objects: list[dict[str, Any]] = Field(default_factory=list)
    error: str | None = None
