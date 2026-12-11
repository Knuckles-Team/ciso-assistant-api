"""The contracts declarations, run 20 of 54, in declaration order."""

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
        "manage-ebios-rm-stakeholders",
        description="Work with ebios rm stakeholders in the ebios rm area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_ebios_rm_stakeholders_list",
                params=(
                    "applied_controls",
                    "category",
                    "current_criticality",
                    "ebios_rm_study",
                    "entity",
                    "is_selected",
                    "limit",
                    "max_pages",
                    "offset",
                    "ordering",
                    "residual_criticality",
                    "search",
                ),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_ebios_rm_stakeholders_cascade_info_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_ebios_rm_stakeholders_category_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_ebios_rm_stakeholders_chart_data_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_ebios_rm_stakeholders_object_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_ebios_rm_stakeholders_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_ebios_rm_stakeholders_batch_action_create",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_ebios_rm_stakeholders_create",
                params=("body",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_ebios_rm_stakeholders_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_ebios_rm_stakeholders_partial_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_ebios_rm_stakeholders_destroy",
                params=("confirm", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-ebios-rm-strategic-scenarios",
        description="Work with ebios rm strategic scenarios in the ebios rm area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_ebios_rm_strategic_scenarios_list",
                params=(
                    "attack_paths",
                    "attack_paths__isnull",
                    "ebios_rm_study",
                    "id",
                    "limit",
                    "max_pages",
                    "offset",
                    "ordering",
                    "search",
                ),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_ebios_rm_strategic_scenarios_cascade_info_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_ebios_rm_strategic_scenarios_object_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_ebios_rm_strategic_scenarios_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_ebios_rm_strategic_scenarios_batch_action_create",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_ebios_rm_strategic_scenarios_create",
                params=("body",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_ebios_rm_strategic_scenarios_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_ebios_rm_strategic_scenarios_partial_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_ebios_rm_strategic_scenarios_destroy",
                params=("confirm", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
)
