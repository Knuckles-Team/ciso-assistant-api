"""The contracts declarations, run 13 of 54, in declaration order."""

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
        "manage-policies-get-gantt-data",
        description="Work with policies get gantt data in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_get_gantt_data_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-get-timeline-info",
        description="Work with policies get timeline info in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_get_timeline_info_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-id",
        description="Work with policies id in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_cascade_info_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_policies_object_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_policies_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_policies_duplicate_create",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_policies_sync_to_reference_control_create",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_policies_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_policies_partial_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_policies_destroy",
                params=("confirm", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-ids",
        description="Work with policies ids in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_ids_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-impact-effort",
        description="Work with policies impact effort in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_impact_effort_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-impact-graph",
        description="Work with policies impact graph in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_impact_graph_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-linked-models",
        description="Work with policies linked models in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_linked_models_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-merge",
        description="Work with policies merge in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_merge_create",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-mss-xlsx",
        description="Work with policies mss xlsx in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_mss_xlsx_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-owner",
        description="Work with policies owner in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_owner_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-per-status",
        description="Work with policies per status in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_per_status_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-priority",
        description="Work with policies priority in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_priority_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-priority-chart-data",
        description="Work with policies priority chart data in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_priority_chart_data_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-status",
        description="Work with policies status in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_status_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-sunburst-data",
        description="Work with policies sunburst data in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_sunburst_data_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-to-review",
        description="Work with policies to review in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_to_review_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-todo",
        description="Work with policies todo in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_todo_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-updatables",
        description="Work with policies updatables in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_updatables_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
)
