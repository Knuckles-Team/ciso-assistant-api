"""The contracts declarations, run 16 of 54, in declaration order."""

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
        "manage-crq-quantitative-risk-hypotheses",
        description="Work with crq quantitative risk hypotheses in the crq area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_hypotheses_list",
                params=(
                    "id",
                    "is_selected",
                    "limit",
                    "max_pages",
                    "offset",
                    "ordering",
                    "quantitative_risk_scenario",
                    "risk_stage",
                    "search",
                ),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_hypotheses_cascade_info_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_hypotheses_default_ref_id_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_hypotheses_lec_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_hypotheses_object_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_hypotheses_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_hypotheses_risk_stage_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_hypotheses_run_simulation_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_hypotheses_batch_action_create",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_hypotheses_create",
                params=("body",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_hypotheses_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_hypotheses_partial_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_hypotheses_destroy",
                params=("confirm", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-crq-quantitative-risk-scenarios",
        description="Work with crq quantitative risk scenarios in the crq area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_scenarios_list",
                params=(
                    "assets",
                    "id",
                    "is_selected",
                    "limit",
                    "max_pages",
                    "offset",
                    "ordering",
                    "priority",
                    "qualifications",
                    "quantitative_risk_study",
                    "search",
                    "status",
                    "threats",
                    "vulnerabilities",
                ),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_scenarios_cascade_info_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_scenarios_default_ref_id_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_scenarios_lec_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_scenarios_object_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_scenarios_priority_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_scenarios_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_scenarios_status_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_scenarios_batch_action_create",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_scenarios_create",
                params=("body",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_scenarios_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_scenarios_partial_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_crq_quantitative_risk_scenarios_destroy",
                params=("confirm", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
)
