"""What CISO Assistant provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    ConnectorDeclaration,
    DashboardCard,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence=(
        "Read and manage a CISO Assistant instance for governance, risk and compliance: risks, "
        "controls, audits, privacy records, incidents and third parties."
    ),
    asks=(
        "Which applied controls are overdue, and who owns them?",
        "Show the open risk scenarios on the payments perimeter, highest rated first.",
        "List the compliance audits for ISO 27001 and how complete each one is.",
    ),
    example=ProfileExample(
        tool="ciso_assistant_api_health_retrieve",
        arguments={},
        text="Returns the health of the CISO Assistant instance; nothing in it changes.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Direct API call",
            can_do="Send any request to the CISO Assistant REST API when no dedicated tool exists.",
            tools=(
                "ciso_assistant_api_request",
            ),
        ),
        ProfilePurpose(
            purpose="Risk assessments",
            can_do="Manage risk assessments, scenarios, matrices and risk acceptances, plus the threats and weakness types they draw on.",
            tools=(
                "ciso_assistant_api_risk_*",
                "ciso_assistant_api_threats_*",
                "ciso_assistant_api_cwes_*",
            ),
        ),
        ProfilePurpose(
            purpose="EBIOS RM",
            can_do="Run EBIOS Risk Manager studies: workshops, feared events, stakeholders, attack paths and operational scenarios.",
            tools=(
                "ciso_assistant_api_ebios_*",
            ),
        ),
        ProfilePurpose(
            purpose="Privacy",
            can_do="Keep the records of processing, data subjects, data transfers and breaches that privacy rules require.",
            tools=(
                "ciso_assistant_api_privacy_*",
            ),
        ),
        ProfilePurpose(
            purpose="Quantitative risk",
            can_do="Model cyber risk in numbers: quantitative studies, scenarios and their loss estimates.",
            tools=(
                "ciso_assistant_api_crq_*",
            ),
        ),
        ProfilePurpose(
            purpose="Controls and policies",
            can_do="Manage applied controls, the reference control catalogue and policies.",
            tools=(
                "ciso_assistant_api_applied_*",
                "ciso_assistant_api_reference_*",
                "ciso_assistant_api_policies_*",
            ),
        ),
        ProfilePurpose(
            purpose="Compliance audits",
            can_do="Run compliance assessments against a framework: requirements, answers, questions and validation flows.",
            tools=(
                "ciso_assistant_api_compliance_*",
                "ciso_assistant_api_requirement_*",
                "ciso_assistant_api_answers_*",
                "ciso_assistant_api_question_*",
                "ciso_assistant_api_questions_*",
                "ciso_assistant_api_validation_*",
            ),
        ),
        ProfilePurpose(
            purpose="Frameworks and libraries",
            can_do="Browse and load frameworks, stored and loaded libraries and the mappings between frameworks.",
            tools=(
                "ciso_assistant_api_frameworks_*",
                "ciso_assistant_api_library_*",
                "ciso_assistant_api_loaded_*",
                "ciso_assistant_api_stored_*",
                "ciso_assistant_api_mapping_*",
            ),
        ),
        ProfilePurpose(
            purpose="Findings, incidents and exceptions",
            can_do="Track findings, incidents with their timelines, vulnerabilities, security advisories and exceptions.",
            tools=(
                "ciso_assistant_api_findings_*",
                "ciso_assistant_api_incidents_*",
                "ciso_assistant_api_timeline_*",
                "ciso_assistant_api_vulnerabilities_*",
                "ciso_assistant_api_security_*",
            ),
        ),
        ProfilePurpose(
            purpose="Third parties",
            can_do="Manage third-party entities, their representatives, solutions and contracts.",
            tools=(
                "ciso_assistant_api_entities_*",
                "ciso_assistant_api_entity_*",
                "ciso_assistant_api_representatives_*",
                "ciso_assistant_api_solutions_*",
                "ciso_assistant_api_contracts_*",
            ),
        ),
        ProfilePurpose(
            purpose="Resilience",
            can_do="Manage business-continuity and resilience records.",
            tools=(
                "ciso_assistant_api_resilience_*",
            ),
        ),
        ProfilePurpose(
            purpose="Project management",
            can_do="Manage project-management records (PMBOK).",
            tools=(
                "ciso_assistant_api_pmbok_*",
            ),
        ),
        ProfilePurpose(
            purpose="Metrology",
            can_do="Manage metrics, their definitions and the measurements recorded against them.",
            tools=(
                "ciso_assistant_api_metrology_*",
            ),
        ),
        ProfilePurpose(
            purpose="Assets",
            can_do="Manage assets and their relationships.",
            tools=(
                "ciso_assistant_api_assets_*",
                "ciso_assistant_api_asset_*",
            ),
        ),
        ProfilePurpose(
            purpose="Tasks and campaigns",
            can_do="Manage recurring tasks, assessment campaigns and journeys.",
            tools=(
                "ciso_assistant_api_task_*",
                "ciso_assistant_api_campaigns_*",
                "ciso_assistant_api_journeys_*",
                "ciso_assistant_api_journey_*",
            ),
        ),
        ProfilePurpose(
            purpose="Documents and evidence",
            can_do="Manage documents, evidence files and comments.",
            tools=(
                "ciso_assistant_api_document_*",
                "ciso_assistant_api_managed_*",
                "ciso_assistant_api_evidences_*",
                "ciso_assistant_api_evidence_*",
                "ciso_assistant_api_comments_*",
            ),
        ),
        ProfilePurpose(
            purpose="Organisation and access",
            can_do="Manage folders, perimeters, users, teams, roles, actors and sign-in (including SAML) settings.",
            tools=(
                "ciso_assistant_api_organisation_*",
                "ciso_assistant_api_folders_*",
                "ciso_assistant_api_perimeters_*",
                "ciso_assistant_api_users_*",
                "ciso_assistant_api_user_*",
                "ciso_assistant_api_teams_*",
                "ciso_assistant_api_role_*",
                "ciso_assistant_api_iam_*",
                "ciso_assistant_api_actors_*",
                "ciso_assistant_api_accounts_*",
            ),
        ),
        ProfilePurpose(
            purpose="Dashboards and search",
            can_do="Read counters, metrics, the governance calendar, aggregated data and exports, and search the whole instance.",
            tools=(
                "ciso_assistant_api_get_*",
                "ciso_assistant_api_agg_*",
                "ciso_assistant_api_analytics_*",
                "ciso_assistant_api_composer_*",
                "ciso_assistant_api_health_*",
                "ciso_assistant_api_search_*",
            ),
        ),
        ProfilePurpose(
            purpose="Settings and integrations",
            can_do="Manage instance settings, integrations, webhooks, presets, labels and terminologies.",
            tools=(
                "ciso_assistant_api_settings_*",
                "ciso_assistant_api_integrations_*",
                "ciso_assistant_api_webhooks_*",
                "ciso_assistant_api_presets_*",
                "ciso_assistant_api_filtering_*",
                "ciso_assistant_api_terminologies_*",
                "ciso_assistant_api_content_*",
                "ciso_assistant_api_csrf_*",
                "ciso_assistant_api_build_*",
                "ciso_assistant_api_data_*",
                "ciso_assistant_api_quick_*",
            ),
        ),
        ProfilePurpose(
            purpose="AI chat",
            can_do="Use the instance's built-in chat assistant and its sessions.",
            tools=(
                "ciso_assistant_api_chat_*",
            ),
        ),
        ProfilePurpose(
            purpose="Backup and restore",
            can_do="Dump the database, restore from a backup and move attachments in bulk.",
            tools=("ciso_assistant_serdes_*", "ciso_assistant_api_serdes_*"),
        ),
        ProfilePurpose(
            purpose="Knowledge graph",
            can_do="Load the instance's records into the knowledge graph as typed nodes.",
            tools=("ciso_ingest",),
        ),
    ),
    settings=(
        ProfileSetting(
            name="CISO_ASSISTANT_URL",
            required=True,
            meaning="Base URL of your CISO Assistant instance.",
            example="https://ciso.example.com",
        ),
        ProfileSetting(
            name="CISO_ASSISTANT_TOKEN_REF",
            required=False,
            meaning="Reference to the API token to sign in with; without a token, give the user name and password references instead.",
            example="<token-reference>",
        ),
        ProfileSetting(
            name="CISO_ASSISTANT_USERNAME_REF",
            required=False,
            meaning="Reference to the user name, for sign-in without a token.",
            example="<username-reference>",
        ),
        ProfileSetting(
            name="CISO_ASSISTANT_PASSWORD_REF",
            required=False,
            meaning="Reference to the password, for sign-in without a token.",
            example="<password-reference>",
        ),
        ProfileSetting(
            name="CISO_ASSISTANT_TLS_PROFILE",
            required=False,
            meaning="Name of the TLS profile used to verify the server certificate.",
            example="default",
        ),
    ),
)

DECLARATION = ConnectorDeclaration.provides_nothing(
    title="CISO Assistant",
    profile=PROFILE,
    dashboard=DashboardCard(widget_type="ciso_assistant", name="CISO Assistant", category="Security", icon="shield-check", env_prefix="CISO_ASSISTANT"),
)
