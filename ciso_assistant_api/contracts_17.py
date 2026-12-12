"""The contracts declarations, run 17 of 54, in declaration order."""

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
        "manage-crq-quantitative-risk-studies",
        description="Work with crq quantitative risk studies in the crq area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_studies_action_plan_budget_overview_list",
                params=("id", "limit", "max_pages", "offset", "ordering", "search"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_studies_action_plan_list",
                params=("id", "limit", "max_pages", "offset", "ordering", "search"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_studies_list",
                params=(
                    "authors",
                    "folder",
                    "genericcollection",
                    "id",
                    "limit",
                    "max_pages",
                    "offset",
                    "ordering",
                    "reviewers",
                    "search",
                    "status",
                ),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_studies_ale_comparison_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_studies_cascade_info_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_studies_combined_ale_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_studies_combined_lec_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_studies_distribution_model_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_studies_executive_summary_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_studies_key_metrics_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_studies_object_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_studies_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_studies_status_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_studies_batch_action_create",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_studies_create",
                params=("body",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_studies_retrigger_all_simulations_create",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_studies_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_studies_partial_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_studies_destroy",
                params=("confirm", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-ebios-rm-attack-paths",
        description="Work with ebios rm attack paths in the ebios rm area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_ebios_rm_attack_paths_list",
                params=(
                    "ebios_rm_study",
                    "id",
                    "is_selected",
                    "limit",
                    "max_pages",
                    "offset",
                    "ordering",
                    "search",
                    "stakeholders",
                    "strategic_scenario",
                    "used",
                ),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_ebios_rm_attack_paths_cascade_info_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_ebios_rm_attack_paths_object_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_ebios_rm_attack_paths_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_ebios_rm_attack_paths_batch_action_create",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_ebios_rm_attack_paths_create",
                params=("body",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_ebios_rm_attack_paths_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_ebios_rm_attack_paths_partial_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_ebios_rm_attack_paths_destroy",
                params=("confirm", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
)
