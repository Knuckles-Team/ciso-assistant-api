"""The contracts declarations, run 51 of 54, in declaration order."""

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
        "manage-task-templates",
        description="Work with task templates in the tasks timeline area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_task_templates_list",
                params=(
                    "applied_controls",
                    "assigned_to",
                    "evidences",
                    "filtering_labels",
                    "folder",
                    "id",
                    "incidents",
                    "is_recurrent",
                    "last_occurrence_status",
                    "limit",
                    "max_pages",
                    "name",
                    "next_occurrence_status",
                    "objectives",
                    "offset",
                    "ordering",
                    "search",
                ),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_task_templates_assigned_to_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_task_templates_calendar_retrieve",
                params=("end", "start"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_task_templates_cascade_info_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_task_templates_export_csv_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_task_templates_export_xlsx_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_task_templates_object_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_task_templates_per_status_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_task_templates_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_task_templates_status_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_task_templates_yearly_review_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_task_templates_batch_action_create",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_task_templates_create",
                params=("body",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_task_templates_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_task_templates_partial_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_task_templates_destroy",
                params=("confirm", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-actors",
        description="Work with actors in the third party area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_actors_list",
                params=("limit", "max_pages", "offset", "ordering", "search"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_actors_cascade_info_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_actors_object_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_actors_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
)
