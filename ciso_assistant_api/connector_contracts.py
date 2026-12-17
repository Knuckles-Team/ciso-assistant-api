"""Tool-use contracts, surface links, data locations and business roles of ciso-assistant-mcp.

Each contract names one resource family and its operations in the order a caller uses
them: list, read, create, update, delete, then the resource actions. The SDK serves
this declaration as the connector's surface ontology and checks it against the served
tools, prompts and skills.
"""

# ruff: noqa: E501
from __future__ import annotations

from scion_sdk.surface_contracts import (
    BusinessRole,
    DataLocation,
    SurfaceLink,
    ToolUseContract,
)

from .contracts_01 import CONTRACTS as _CONTRACTS_01
from .contracts_02 import CONTRACTS as _CONTRACTS_02
from .contracts_03 import CONTRACTS as _CONTRACTS_03
from .contracts_04 import CONTRACTS as _CONTRACTS_04
from .contracts_05 import CONTRACTS as _CONTRACTS_05
from .contracts_06 import CONTRACTS as _CONTRACTS_06
from .contracts_07 import CONTRACTS as _CONTRACTS_07
from .contracts_08 import CONTRACTS as _CONTRACTS_08
from .contracts_09 import CONTRACTS as _CONTRACTS_09
from .contracts_10 import CONTRACTS as _CONTRACTS_10
from .contracts_11 import CONTRACTS as _CONTRACTS_11
from .contracts_12 import CONTRACTS as _CONTRACTS_12
from .contracts_13 import CONTRACTS as _CONTRACTS_13
from .contracts_14 import CONTRACTS as _CONTRACTS_14
from .contracts_15 import CONTRACTS as _CONTRACTS_15
from .contracts_16 import CONTRACTS as _CONTRACTS_16
from .contracts_17 import CONTRACTS as _CONTRACTS_17
from .contracts_18 import CONTRACTS as _CONTRACTS_18
from .contracts_19 import CONTRACTS as _CONTRACTS_19
from .contracts_20 import CONTRACTS as _CONTRACTS_20
from .contracts_21 import CONTRACTS as _CONTRACTS_21
from .contracts_22 import CONTRACTS as _CONTRACTS_22
from .contracts_23 import CONTRACTS as _CONTRACTS_23
from .contracts_24 import CONTRACTS as _CONTRACTS_24
from .contracts_25 import CONTRACTS as _CONTRACTS_25
from .contracts_26 import CONTRACTS as _CONTRACTS_26
from .contracts_27 import CONTRACTS as _CONTRACTS_27
from .contracts_28 import CONTRACTS as _CONTRACTS_28
from .contracts_29 import CONTRACTS as _CONTRACTS_29
from .contracts_30 import CONTRACTS as _CONTRACTS_30
from .contracts_31 import CONTRACTS as _CONTRACTS_31
from .contracts_32 import CONTRACTS as _CONTRACTS_32
from .contracts_33 import CONTRACTS as _CONTRACTS_33
from .contracts_34 import CONTRACTS as _CONTRACTS_34
from .contracts_35 import CONTRACTS as _CONTRACTS_35
from .contracts_36 import CONTRACTS as _CONTRACTS_36
from .contracts_37 import CONTRACTS as _CONTRACTS_37
from .contracts_38 import CONTRACTS as _CONTRACTS_38
from .contracts_39 import CONTRACTS as _CONTRACTS_39
from .contracts_40 import CONTRACTS as _CONTRACTS_40
from .contracts_41 import CONTRACTS as _CONTRACTS_41
from .contracts_42 import CONTRACTS as _CONTRACTS_42
from .contracts_43 import CONTRACTS as _CONTRACTS_43
from .contracts_44 import CONTRACTS as _CONTRACTS_44
from .contracts_45 import CONTRACTS as _CONTRACTS_45
from .contracts_46 import CONTRACTS as _CONTRACTS_46
from .contracts_47 import CONTRACTS as _CONTRACTS_47
from .contracts_48 import CONTRACTS as _CONTRACTS_48
from .contracts_49 import CONTRACTS as _CONTRACTS_49
from .contracts_50 import CONTRACTS as _CONTRACTS_50
from .contracts_51 import CONTRACTS as _CONTRACTS_51
from .contracts_52 import CONTRACTS as _CONTRACTS_52
from .contracts_53 import CONTRACTS as _CONTRACTS_53
from .contracts_54 import CONTRACTS as _CONTRACTS_54
from .links_01 import LINKS as _LINKS_01
from .links_02 import LINKS as _LINKS_02
from .links_03 import LINKS as _LINKS_03
from .links_04 import LINKS as _LINKS_04
from .links_05 import LINKS as _LINKS_05
from .links_06 import LINKS as _LINKS_06
from .links_07 import LINKS as _LINKS_07
from .links_08 import LINKS as _LINKS_08
from .links_09 import LINKS as _LINKS_09
from .links_10 import LINKS as _LINKS_10
from .links_11 import LINKS as _LINKS_11
from .links_12 import LINKS as _LINKS_12
from .roles_01 import ROLES as _ROLES_01

CONTRACTS: tuple[ToolUseContract, ...] = (
    _CONTRACTS_01
    + _CONTRACTS_02
    + _CONTRACTS_03
    + _CONTRACTS_04
    + _CONTRACTS_05
    + _CONTRACTS_06
    + _CONTRACTS_07
    + _CONTRACTS_08
    + _CONTRACTS_09
    + _CONTRACTS_10
    + _CONTRACTS_11
    + _CONTRACTS_12
    + _CONTRACTS_13
    + _CONTRACTS_14
    + _CONTRACTS_15
    + _CONTRACTS_16
    + _CONTRACTS_17
    + _CONTRACTS_18
    + _CONTRACTS_19
    + _CONTRACTS_20
    + _CONTRACTS_21
    + _CONTRACTS_22
    + _CONTRACTS_23
    + _CONTRACTS_24
    + _CONTRACTS_25
    + _CONTRACTS_26
    + _CONTRACTS_27
    + _CONTRACTS_28
    + _CONTRACTS_29
    + _CONTRACTS_30
    + _CONTRACTS_31
    + _CONTRACTS_32
    + _CONTRACTS_33
    + _CONTRACTS_34
    + _CONTRACTS_35
    + _CONTRACTS_36
    + _CONTRACTS_37
    + _CONTRACTS_38
    + _CONTRACTS_39
    + _CONTRACTS_40
    + _CONTRACTS_41
    + _CONTRACTS_42
    + _CONTRACTS_43
    + _CONTRACTS_44
    + _CONTRACTS_45
    + _CONTRACTS_46
    + _CONTRACTS_47
    + _CONTRACTS_48
    + _CONTRACTS_49
    + _CONTRACTS_50
    + _CONTRACTS_51
    + _CONTRACTS_52
    + _CONTRACTS_53
    + _CONTRACTS_54
)
LINKS: tuple[SurfaceLink, ...] = (
    _LINKS_01
    + _LINKS_02
    + _LINKS_03
    + _LINKS_04
    + _LINKS_05
    + _LINKS_06
    + _LINKS_07
    + _LINKS_08
    + _LINKS_09
    + _LINKS_10
    + _LINKS_11
    + _LINKS_12
)
ROLES: tuple[BusinessRole, ...] = _ROLES_01


LOCATIONS: tuple[DataLocation, ...] = (
    DataLocation(
        "ciso-compliance-assessments",
        ("Audit",),
        "CISO_ASSISTANT_URL",
        "ciso_assistant_api_compliance_assessments_list",
        federation_key="id",
    ),
    DataLocation(
        "ciso-risk-scenarios",
        ("RiskScenario",),
        "CISO_ASSISTANT_URL",
        "ciso_assistant_api_risk_scenarios_list",
        federation_key="id",
    ),
    DataLocation(
        "ciso-risk-assessments",
        ("RiskAssessment",),
        "CISO_ASSISTANT_URL",
        "ciso_assistant_api_risk_assessments_list",
        federation_key="id",
    ),
    DataLocation(
        "ciso-applied-controls",
        ("Control",),
        "CISO_ASSISTANT_URL",
        "ciso_assistant_api_applied_controls_list",
        federation_key="id",
    ),
    DataLocation(
        "ciso-incidents",
        ("Incident",),
        "CISO_ASSISTANT_URL",
        "ciso_assistant_api_incidents_list",
        federation_key="id",
    ),
    DataLocation(
        "ciso-evidence",
        ("Evidence",),
        "CISO_ASSISTANT_URL",
        "ciso_assistant_api_evidences_list",
        federation_key="id",
    ),
    DataLocation(
        "ciso-assets",
        ("Asset",),
        "CISO_ASSISTANT_URL",
        "ciso_assistant_api_assets_list",
        federation_key="id",
    ),
    DataLocation(
        "ciso-frameworks",
        ("Framework",),
        "CISO_ASSISTANT_URL",
        "ciso_assistant_api_frameworks_list",
        federation_key="id",
    ),
    DataLocation(
        "ciso-threats",
        ("Threat",),
        "CISO_ASSISTANT_URL",
        "ciso_assistant_api_threats_list",
        federation_key="id",
    ),
    DataLocation(
        "ciso-vulnerabilities",
        ("Vulnerability",),
        "CISO_ASSISTANT_URL",
        "ciso_assistant_api_vulnerabilities_list",
        federation_key="id",
    ),
)

#: What each hand-written tool does: read, write (adds or edits, recoverable) or destructive
#: (overwrites, deletes, sends, runs code or changes access); served as the tool's annotations.
EFFECTS = {
    "ciso_assistant_api_risk_acceptances_submit_create": "destructive",
    "ciso_assistant_api_document_revisions_submit_for_review_create": "destructive",
    "ciso_assistant_api_request": "destructive",
    "ciso_ingest": "write",
}
