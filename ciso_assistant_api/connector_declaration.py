"""What CISO Assistant provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    ConnectorDeclaration,
    DashboardCard,
)

DECLARATION = ConnectorDeclaration.provides_nothing(
    title="CISO Assistant",
    dashboard=DashboardCard(widget_type="ciso_assistant", name="CISO Assistant", category="Security", icon="shield-check", env_prefix="CISO_ASSISTANT"),
)
