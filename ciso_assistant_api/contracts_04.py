"""The contracts declarations, run 4 of 54, in declaration order."""

from scion_sdk.surface_contracts import (
    ToolStep,
    ToolUseContract,
)

from .contracts_helpers import (
    _DENIED,
    _MISSING,
)

CONTRACTS = (
    ToolUseContract(
        "manage-assets",
        description="Work with assets in the assets area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_assets_list",
                params=(
                    "applied_controls",
                    "asset_class",
                    "dora_criticality_assessment",
                    "dora_discontinuing_impact",
                    "dora_licenced_activity",
                    "ebios_rm_studies",
                    "exclude_children",
                    "exclude_parents",
                    "filtering_labels",
                    "folder",
                    "id",
                    "is_business_function",
                    "limit",
                    "max_pages",
                    "name",
                    "offset",
                    "ordering",
                    "organisation_objectives",
                    "parent_assets",
                    "personal_data",
                    "risk_scenarios",
                    "search",
                    "security_exceptions",
                    "type",
                    "vulnerabilities",
                ),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_assets_asset_class_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_assets_autocomplete_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_assets_cascade_info_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_assets_disaster_recovery_objectives_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_assets_dora_criticality_assessment_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_assets_dora_discontinuing_impact_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_assets_dora_licenced_activity_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_assets_export_csv_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_assets_export_xlsx_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_assets_graph_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_assets_ids_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_assets_object_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_assets_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_assets_security_objectives_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_assets_type_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_assets_batch_action_create",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_assets_batch_create_create",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_assets_create",
                params=("body",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_assets_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_assets_partial_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_assets_destroy",
                params=("confirm", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-accounts",
        description="Work with accounts in the auth users area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_accounts_saml_download_cert_retrieve",
                params=("organization_slug",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_accounts_saml_generate_keys_create",
                params=("organization_slug",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-csrf",
        description="Work with csrf in the auth users area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_csrf_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
)
