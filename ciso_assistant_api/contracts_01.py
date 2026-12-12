"""The contracts declarations, run 1 of 54, in declaration order."""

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
        "manage-api-request",
        description="Work with api request in the admin area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_request",
                params=("endpoint", "method", "params_json"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-agg-data",
        description="Work with agg data in the analytics metrology area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_agg_data_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-analytics",
        description="Work with analytics in the analytics metrology area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_analytics_export_xlsx_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-composer-data",
        description="Work with composer data in the analytics metrology area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_composer_data_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-get-audits-metrics",
        description="Work with get audits metrics in the analytics metrology area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_get_audits_metrics_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-get-combined-assessments-status",
        description="Work with get combined assessments status in the analytics metrology area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_get_combined_assessments_status_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-get-counters",
        description="Work with get counters in the analytics metrology area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_get_counters_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-get-governance-calendar-data",
        description="Work with get governance calendar data in the analytics metrology area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_get_governance_calendar_data_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-get-metrics",
        description="Work with get metrics in the analytics metrology area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_get_metrics_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-metrology-builtin-metric-samples",
        description="Work with metrology builtin metric samples in the analytics metrology area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_metrology_builtin_metric_samples_list",
                params=(
                    "content_type",
                    "date",
                    "id",
                    "limit",
                    "max_pages",
                    "object_id",
                    "offset",
                    "ordering",
                    "search",
                ),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_metrology_builtin_metric_samples_cascade_info_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_metrology_builtin_metric_samples_for_object_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_metrology_builtin_metric_samples_object_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_metrology_builtin_metric_samples_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_metrology_builtin_metric_samples_supported_models_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_metrology_builtin_metric_samples_batch_action_create",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_metrology_builtin_metric_samples_create",
                params=("body",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_metrology_builtin_metric_samples_refresh_create",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_metrology_builtin_metric_samples_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_metrology_builtin_metric_samples_partial_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_metrology_builtin_metric_samples_destroy",
                params=("confirm", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-metrology-custom-metric-samples",
        description="Work with metrology custom metric samples in the analytics metrology area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_metrology_custom_metric_samples_list",
                params=(
                    "evidence_revision",
                    "folder",
                    "id",
                    "limit",
                    "max_pages",
                    "metric_instance",
                    "offset",
                    "ordering",
                    "search",
                ),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_metrology_custom_metric_samples_cascade_info_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_metrology_custom_metric_samples_object_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_metrology_custom_metric_samples_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_metrology_custom_metric_samples_batch_action_create",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_metrology_custom_metric_samples_create",
                params=("body",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_metrology_custom_metric_samples_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_metrology_custom_metric_samples_partial_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_metrology_custom_metric_samples_destroy",
                params=("confirm", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
)
