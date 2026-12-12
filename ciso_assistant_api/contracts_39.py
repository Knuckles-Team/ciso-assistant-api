"""The contracts declarations, run 39 of 54, in declaration order."""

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
        "manage-pmbok-responsibility-matrix-activities",
        description="Work with pmbok responsibility matrix activities in the resilience area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_pmbok_responsibility_matrix_activities_list",
                params=(
                    "id",
                    "limit",
                    "matrix",
                    "max_pages",
                    "offset",
                    "ordering",
                    "search",
                ),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_pmbok_responsibility_matrix_activities_cascade_info_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_pmbok_responsibility_matrix_activities_object_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_pmbok_responsibility_matrix_activities_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_pmbok_responsibility_matrix_activities_batch_action_create",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_pmbok_responsibility_matrix_activities_create",
                params=("body",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_pmbok_responsibility_matrix_activities_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_pmbok_responsibility_matrix_activities_partial_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_pmbok_responsibility_matrix_activities_destroy",
                params=("confirm", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-pmbok-responsibility-matrix-actors",
        description="Work with pmbok responsibility matrix actors in the resilience area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_pmbok_responsibility_matrix_actors_list",
                params=(
                    "actor",
                    "id",
                    "limit",
                    "matrix",
                    "max_pages",
                    "offset",
                    "ordering",
                    "search",
                ),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_pmbok_responsibility_matrix_actors_cascade_info_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_pmbok_responsibility_matrix_actors_object_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_pmbok_responsibility_matrix_actors_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_pmbok_responsibility_matrix_actors_batch_action_create",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_pmbok_responsibility_matrix_actors_create",
                params=("body",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_pmbok_responsibility_matrix_actors_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_pmbok_responsibility_matrix_actors_partial_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_pmbok_responsibility_matrix_actors_destroy",
                params=("confirm", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-pmbok-responsibility-roles",
        description="Work with pmbok responsibility roles in the resilience area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_pmbok_responsibility_roles_list",
                params=(
                    "builtin",
                    "folder",
                    "id",
                    "is_visible",
                    "limit",
                    "max_pages",
                    "offset",
                    "ordering",
                    "search",
                    "taxonomy",
                ),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_pmbok_responsibility_roles_cascade_info_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_pmbok_responsibility_roles_object_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_pmbok_responsibility_roles_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_pmbok_responsibility_roles_taxonomy_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
)
