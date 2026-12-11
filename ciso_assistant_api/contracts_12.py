"""The contracts declarations, run 12 of 54, in declaration order."""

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
        "manage-compliance-assessments-per-status",
        description="Work with compliance assessments per status in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_compliance_assessments_per_status_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-compliance-assessments-quality-check",
        description="Work with compliance assessments quality check in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_compliance_assessments_quality_check_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-compliance-assessments-recap",
        description="Work with compliance assessments recap in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_compliance_assessments_recap_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-compliance-assessments-score-calculation-method",
        description="Work with compliance assessments score calculation method in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_compliance_assessments_score_calculation_method_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-compliance-assessments-status",
        description="Work with compliance assessments status in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_compliance_assessments_status_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-mapping-libraries",
        description="Work with mapping libraries in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_mapping_libraries_list",
                params=(
                    "limit",
                    "locale",
                    "max_pages",
                    "offset",
                    "ordering",
                    "packager",
                    "provider",
                    "search",
                ),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies",
        description="Work with policies in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_list",
                params=(
                    "assets",
                    "category",
                    "compliance_assessments",
                    "control_impact",
                    "csf_function",
                    "effort",
                    "eta",
                    "eta__gt",
                    "eta__gte",
                    "eta__lt",
                    "eta__lte",
                    "eta__month",
                    "eta__year",
                    "evidences",
                    "filtering_labels",
                    "findings",
                    "findings_assessments",
                    "folder",
                    "genericcollection",
                    "id",
                    "incidents",
                    "is_assigned",
                    "limit",
                    "linked_models",
                    "max_pages",
                    "name",
                    "objectives",
                    "offset",
                    "ordering",
                    "owner",
                    "priority",
                    "processings",
                    "progress_field",
                    "ref_id",
                    "reference_control",
                    "requirement_assessments",
                    "risk_assessments",
                    "risk_scenarios",
                    "risk_scenarios_e",
                    "search",
                    "security_exceptions",
                    "stakeholders",
                    "status",
                    "to_review",
                    "todo",
                ),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_policies_create",
                params=("body",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-analytics",
        description="Work with policies analytics in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_analytics_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-autocomplete",
        description="Work with policies autocomplete in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_autocomplete_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-batch-action",
        description="Work with policies batch action in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_batch_action_create",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-category",
        description="Work with policies category in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_category_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-control-impact",
        description="Work with policies control impact in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_control_impact_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-csf-function",
        description="Work with policies csf function in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_csf_function_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-effort",
        description="Work with policies effort in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_effort_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-export-csv",
        description="Work with policies export csv in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_export_csv_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-export-xlsx",
        description="Work with policies export xlsx in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_export_xlsx_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-policies-get-controls-info",
        description="Work with policies get controls info in the compliance area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_policies_get_controls_info_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
)
