"""The served client: the generated client plus the served surface overlays.

Two overlays ride on the generated client:

* the link keys of the control evidence link (compliance assessments list);
* the closed named output models of R006 — every flagged configuration or
  credential-capable read returns a fixed-field model from
  ``output_models.py`` built by an allowlist pick, so a new upstream field can
  never leak, and the value-bearing tools among them are declared destructive
  by ``effects.py`` at import time (the override declarations ride there too).
"""

from __future__ import annotations

from typing import Any

from pydantic import BaseModel

from ciso_assistant_api.api_client import Api as GeneratedApi
from ciso_assistant_api.ciso_assistant_models import Response
from ciso_assistant_api.link_keys import with_control_keys
from ciso_assistant_api.output_models import (
    CascadeInfoRead,
    ChoicesRead,
    IntegrationConfigListRead,
    IntegrationConfigRow,
    IntegrationProviderListRead,
    IntegrationProviderRow,
    RemoteObjectsRead,
    SSOInfoRead,
    SSOSettingsRead,
    SSOSettingsWriteRead,
)


def _pick(model: type[BaseModel], data: Any) -> Any:
    """The allowlist pick: copy only the model's own fields out of a payload.

    A field the model does not name is dropped — never stripped by a
    denylist, so a new upstream secret-like field cannot leak through.
    """
    if not isinstance(data, dict):
        raise TypeError(
            f"{model.__name__} needs an object payload, " f"got {type(data).__name__}"
        )
    return model(**{name: data[name] for name in model.model_fields if name in data})


def _rows(model: type[BaseModel], data: Any) -> list[Any]:
    """The allowlist pick over a list payload (the client flattens pages)."""
    if not isinstance(data, list):
        raise TypeError(
            f"{model.__name__} needs a list payload, got {type(data).__name__}"
        )
    return [_pick(model, row) for row in data if isinstance(row, dict)]


def _choices(data: Any) -> ChoicesRead:
    """The closed choices envelope: every key passes through, typed values."""
    if not isinstance(data, dict):
        raise TypeError(
            f"ChoicesRead needs an object payload, got {type(data).__name__}"
        )
    return ChoicesRead(choices={str(key): str(value) for key, value in data.items()})


def _remote_objects(data: Any) -> RemoteObjectsRead:
    """The closed envelope for the plugin-defined remote-objects payload."""
    if isinstance(data, list):
        return RemoteObjectsRead(objects=data)
    if isinstance(data, dict):
        message = data.get("error")
        if message is None:
            message = data.get("message")
        if message is None:
            return RemoteObjectsRead(error=str(data))
        return RemoteObjectsRead(error=str(message))
    return RemoteObjectsRead(error=None if data is None else str(data))


class Api(GeneratedApi):
    """Composite CISO Assistant API client whose assessment list carries control keys."""

    __slots__ = ()

    def api_compliance_assessments_list(self, **kwargs) -> Response:
        """Every compliance assessment, each with its framework and reference control key."""
        response = super().api_compliance_assessments_list(**kwargs)
        return response.model_copy(update={"data": with_control_keys(response.data)})

    # ------------------------------------------------------------- SSO reads

    def api_settings_sso_retrieve(self, **kwargs) -> SSOSettingsRead:
        """The single SSO settings row; the secret fields stay upstream, masked or not."""
        return _pick(SSOSettingsRead, super().api_settings_sso_retrieve(**kwargs).data)

    def api_settings_sso_info_retrieve(self, **kwargs) -> SSOInfoRead:
        """Whether SSO is on, the SP entity id and the callback URL — three fixed fields."""
        return _pick(SSOInfoRead, super().api_settings_sso_info_retrieve(**kwargs).data)

    def api_settings_sso_cascade_info_retrieve(self, **kwargs) -> CascadeInfoRead:
        """The fixed three-bucket deletion preview of the SSO settings."""
        return _pick(
            CascadeInfoRead,
            super().api_settings_sso_cascade_info_retrieve(**kwargs).data,
        )

    def api_settings_sso_object_retrieve(self, **kwargs) -> SSOSettingsWriteRead:
        """The SSO write form with every secret field dropped; destructive upstream."""
        return _pick(
            SSOSettingsWriteRead,
            super().api_settings_sso_object_retrieve(**kwargs).data,
        )

    def api_settings_sso_provider_retrieve(self, **kwargs) -> ChoicesRead:
        """The allauth provider registry as a closed choices envelope."""
        return _choices(super().api_settings_sso_provider_retrieve(**kwargs).data)

    # ------------------------------------------------------- integration reads

    def api_integrations_configs_cascade_info_retrieve(
        self, **kwargs
    ) -> CascadeInfoRead:
        """The fixed three-bucket deletion preview of one integration configuration."""
        return _pick(
            CascadeInfoRead,
            super().api_integrations_configs_cascade_info_retrieve(**kwargs).data,
        )

    def api_integrations_configs_list(self, **kwargs) -> IntegrationConfigListRead:
        """The configuration list; credential-capable row fields are dropped."""
        return IntegrationConfigListRead(
            configs=_rows(
                IntegrationConfigRow,
                super().api_integrations_configs_list(**kwargs).data,
            )
        )

    def api_integrations_configs_retrieve(self, **kwargs) -> IntegrationConfigRow:
        """One configuration row; credential-capable fields are dropped."""
        return _pick(
            IntegrationConfigRow,
            super().api_integrations_configs_retrieve(**kwargs).data,
        )

    def api_integrations_configs_object_retrieve(
        self, **kwargs
    ) -> IntegrationConfigRow:
        """The write form of one configuration row; credential fields are dropped."""
        return _pick(
            IntegrationConfigRow,
            super().api_integrations_configs_object_retrieve(**kwargs).data,
        )

    def api_integrations_configs_remote_objects_retrieve(
        self, **kwargs
    ) -> RemoteObjectsRead:
        """The plugin-defined remote payload behind a closed envelope; destructive."""
        return _remote_objects(
            super().api_integrations_configs_remote_objects_retrieve(**kwargs).data
        )

    def api_integrations_providers_list(self, **kwargs) -> IntegrationProviderListRead:
        """The provider list — id, name, provider_type and is_active per row."""
        return IntegrationProviderListRead(
            providers=_rows(
                IntegrationProviderRow,
                super().api_integrations_providers_list(**kwargs).data,
            )
        )

    # ------------------------------------------------------- choice-map reads

    def api_frameworks_provider_retrieve(self, **kwargs) -> ChoicesRead:
        """The framework providers in the database, as a closed choices envelope."""
        return _choices(super().api_frameworks_provider_retrieve(**kwargs).data)

    def api_reference_controls_provider_retrieve(self, **kwargs) -> ChoicesRead:
        """The reference-control providers in the database, as a closed envelope."""
        return _choices(super().api_reference_controls_provider_retrieve(**kwargs).data)

    def api_risk_matrices_provider_retrieve(self, **kwargs) -> ChoicesRead:
        """The risk-matrix providers in the database, as a closed envelope."""
        return _choices(super().api_risk_matrices_provider_retrieve(**kwargs).data)

    def api_threats_provider_retrieve(self, **kwargs) -> ChoicesRead:
        """The threat providers in the database, as a closed envelope."""
        return _choices(super().api_threats_provider_retrieve(**kwargs).data)

    def api_requirement_mapping_sets_provider_retrieve(self, **kwargs) -> ChoicesRead:
        """The requirement-mapping-set providers, as a closed envelope."""
        return _choices(
            super().api_requirement_mapping_sets_provider_retrieve(**kwargs).data
        )

    def api_stored_libraries_provider_retrieve(self, **kwargs) -> ChoicesRead:
        """The stored-library providers, as a closed envelope."""
        return _choices(super().api_stored_libraries_provider_retrieve(**kwargs).data)

    def api_metrology_metric_definitions_provider_retrieve(
        self, **kwargs
    ) -> ChoicesRead:
        """The metric-definition providers, as a closed envelope."""
        return _choices(
            super().api_metrology_metric_definitions_provider_retrieve(**kwargs).data
        )

    # ------------------------------------------------------ DORA choice reads

    def api_entities_dora_provider_person_type_retrieve(self, **kwargs) -> ChoicesRead:
        """The fixed DORA provider person-type codes, as a closed envelope."""
        return _choices(
            super().api_entities_dora_provider_person_type_retrieve(**kwargs).data
        )

    def api_solutions_dora_alternative_providers_identified_retrieve(
        self, **kwargs
    ) -> ChoicesRead:
        """The fixed DORA yes/no assessment codes, as a closed envelope."""
        return _choices(
            super()
            .api_solutions_dora_alternative_providers_identified_retrieve(**kwargs)
            .data
        )
