"""The contracts declarations, run 10 of 54, in declaration order."""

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
        "manage-applied-controls-priority",
        description="Work with applied controls priority in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_applied_controls_priority_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-applied-controls-priority-chart-data",
        description="Work with applied controls priority chart data in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_applied_controls_priority_chart_data_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-applied-controls-status",
        description="Work with applied controls status in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_applied_controls_status_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-applied-controls-sunburst-data",
        description="Work with applied controls sunburst data in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_applied_controls_sunburst_data_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-applied-controls-to-review",
        description="Work with applied controls to review in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_applied_controls_to_review_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-applied-controls-todo",
        description="Work with applied controls todo in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_applied_controls_todo_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-applied-controls-updatables",
        description="Work with applied controls updatables in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_applied_controls_updatables_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-compliance-assessments",
        description="Work with compliance assessments in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_compliance_assessments_list",
                params=(
                    "assets",
                    "authors",
                    "campaign",
                    "ebios_rm_studies",
                    "evidences",
                    "folder",
                    "framework",
                    "genericcollection",
                    "id",
                    "limit",
                    "max_pages",
                    "name",
                    "offset",
                    "ordering",
                    "perimeter",
                    "ref_id",
                    "reviewers",
                    "search",
                    "status",
                ),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_compliance_assessments_create",
                params=("body",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-compliance-assessments-analytics",
        description="Work with compliance assessments analytics in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_compliance_assessments_analytics_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-compliance-assessments-auditee-dashboard",
        description="Work with compliance assessments auditee dashboard in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_compliance_assessments_auditee_dashboard_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-compliance-assessments-batch-action",
        description="Work with compliance assessments batch action in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_compliance_assessments_batch_action_create",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
)
