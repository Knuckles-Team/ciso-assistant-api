"""The contracts declarations, run 26 of 54, in declaration order."""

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
        "manage-stored-libraries",
        description="Work with stored libraries in the frameworks libraries area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_stored_libraries_list",
                params=(
                    "filtering_labels",
                    "id",
                    "is_custom",
                    "is_loaded",
                    "is_preset",
                    "is_update",
                    "limit",
                    "locale",
                    "max_pages",
                    "object_type",
                    "offset",
                    "ordering",
                    "packager",
                    "provider",
                    "search",
                    "urn",
                    "version",
                ),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_stored_libraries_cascade_info_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_stored_libraries_content_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_stored_libraries_locale_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_stored_libraries_object_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_stored_libraries_object_type_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_stored_libraries_provider_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_stored_libraries_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_stored_libraries_tree_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_stored_libraries_batch_action_create",
                params=("body",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_stored_libraries_create",
                params=("body",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_stored_libraries_import_create",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_stored_libraries_unload_create",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_stored_libraries_upload_create",
                params=("body",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_stored_libraries_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_stored_libraries_partial_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_stored_libraries_destroy",
                params=("confirm", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-terminologies",
        description="Work with terminologies in the frameworks libraries area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_terminologies_list",
                params=(
                    "builtin",
                    "field_path",
                    "folder",
                    "id",
                    "is_visible",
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
                "ciso_assistant_api_terminologies_cascade_info_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_terminologies_field_path_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_terminologies_object_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_terminologies_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_terminologies_batch_action_create",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_terminologies_create",
                params=("body",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_terminologies_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_terminologies_partial_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_terminologies_destroy",
                params=("confirm", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
)
