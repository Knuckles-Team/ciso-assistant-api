"""The contracts declarations, run 9 of 54, in declaration order."""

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
        "manage-applied-controls-batch-action",
        description="Work with applied controls batch action in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_applied_controls_batch_action_create",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-applied-controls-category",
        description="Work with applied controls category in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_applied_controls_category_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-applied-controls-control-impact",
        description="Work with applied controls control impact in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_applied_controls_control_impact_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-applied-controls-csf-function",
        description="Work with applied controls csf function in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_applied_controls_csf_function_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-applied-controls-effort",
        description="Work with applied controls effort in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_applied_controls_effort_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-applied-controls-export-csv",
        description="Work with applied controls export csv in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_applied_controls_export_csv_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-applied-controls-export-xlsx",
        description="Work with applied controls export xlsx in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_applied_controls_export_xlsx_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-applied-controls-get-controls-info",
        description="Work with applied controls get controls info in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_applied_controls_get_controls_info_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-applied-controls-get-gantt-data",
        description="Work with applied controls get gantt data in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_applied_controls_get_gantt_data_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-applied-controls-get-timeline-info",
        description="Work with applied controls get timeline info in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_applied_controls_get_timeline_info_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-applied-controls-id",
        description="Work with applied controls id in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_applied_controls_cascade_info_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_applied_controls_object_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_applied_controls_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_applied_controls_duplicate_create",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_applied_controls_sync_to_reference_control_create",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_applied_controls_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_applied_controls_partial_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_applied_controls_destroy",
                params=("confirm", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-applied-controls-ids",
        description="Work with applied controls ids in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_applied_controls_ids_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-applied-controls-impact-effort",
        description="Work with applied controls impact effort in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_applied_controls_impact_effort_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-applied-controls-impact-graph",
        description="Work with applied controls impact graph in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_applied_controls_impact_graph_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-applied-controls-linked-models",
        description="Work with applied controls linked models in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_applied_controls_linked_models_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-applied-controls-merge",
        description="Work with applied controls merge in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_applied_controls_merge_create",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-applied-controls-mss-xlsx",
        description="Work with applied controls mss xlsx in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_applied_controls_mss_xlsx_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-applied-controls-owner",
        description="Work with applied controls owner in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_applied_controls_owner_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-applied-controls-per-status",
        description="Work with applied controls per status in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_applied_controls_per_status_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
)
