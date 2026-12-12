"""The contracts declarations, run 31 of 54, in declaration order."""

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
        "manage-timeline-entries",
        description="Work with timeline entries in the incidents area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_timeline_entries_list",
                params=(
                    "id",
                    "incident",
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
                "ciso_assistant_api_timeline_entries_cascade_info_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_timeline_entries_entry_type_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_timeline_entries_object_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_timeline_entries_retrieve",
                params=("id",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_timeline_entries_batch_action_create",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_timeline_entries_create",
                params=("body",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_timeline_entries_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_timeline_entries_partial_update",
                params=("body", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
            ToolStep(
                "ciso_assistant_api_timeline_entries_destroy",
                params=("confirm", "id"),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-attachment-metadata",
        description="Work with attachment metadata in the integrations area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_serdes_attachment_metadata_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-batch-download-attachments",
        description="Work with batch download attachments in the integrations area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_serdes_batch_download_attachments_create",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-batch-upload-attachments",
        description="Work with batch upload attachments in the integrations area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_serdes_batch_upload_attachments_create",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-build",
        description="Work with build in the integrations area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_build_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-content-types",
        description="Work with content types in the integrations area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_content_types_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-data-wizard",
        description="Work with data wizard in the integrations area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_data_wizard_load_file_create",
                params=("body",),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-dump-db",
        description="Work with dump db in the integrations area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_serdes_dump_db_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-full-restore",
        description="Work with full restore in the integrations area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_serdes_full_restore_create",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
    ToolUseContract(
        "manage-health",
        description="Work with health in the integrations area: find records, read one, and change it with approval",
        steps=(
            ToolStep(
                "ciso_assistant_api_health_retrieve",
                params=(),
                result=("result",),
                refusals=(_DENIED, _MISSING),
            ),
        ),
    ),
)
