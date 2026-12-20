#!/usr/bin/env python

import importlib
import inspect
import warnings

# Suppress RequestsDependencyWarning due to chardet 6.x / requests 2.32.x mismatch
# Centralized here to ensure it runs before any sub-package imports
warnings.filterwarnings("ignore", message=".*urllib3.*or chardet.*")

__all__: list[str] = []

CORE_MODULES = [
    "ciso_assistant_api.api_client",
]

OPTIONAL_MODULES = {
    "ciso_assistant_api.mcp_server": "mcp",
}


def _import_module_safely(module_name: str):
    """Try to import a module and return it, or None if not available."""
    try:
        return importlib.import_module(module_name)
    except ImportError:
        return None


def _expose_members(module):
    """Expose public classes and functions from a module into globals and __all__."""
    for name, obj in inspect.getmembers(module):
        if (inspect.isclass(obj) or inspect.isfunction(obj)) and not name.startswith(
            "_"
        ):
            globals()[name] = obj
            __all__.append(name)


for module_name in CORE_MODULES:
    try:
        module = importlib.import_module(module_name)
        _expose_members(module)
    except ImportError:
        pass

# The R006 effect declarations must land before any surface is served:
# importing this module applies the verb-keyed declaration loop at import
# time (the effect-check imports the api package, which runs this init first).
importlib.import_module("ciso_assistant_api.effects")

for module_name, extra_name in OPTIONAL_MODULES.items():
    module = _import_module_safely(module_name)
    globals()[f"_{extra_name.upper()}_AVAILABLE"] = module is not None
    if module is not None:
        _expose_members(module)

__all__.extend(["_MCP_AVAILABLE", "_AGENT_AVAILABLE"])


"""
ciso-assistant-api

Python CISO Assistant API client + MCP server + A2A agent with 100% API coverage

CONCEPT:AU-ECO.connector.ciso-assistant — CISO Assistant GRC connector (api-client + MCP + A2A).
"""


from scion_sdk.connector import Connector
from scion_sdk.connector_hooks import RegistrationContext


def _register_legacy_surface(context: RegistrationContext) -> None:
    """Reuse the existing server registrations through the public SDK hook."""
    from ciso_assistant_api.mcp_server import register_server_surface

    context.settings._ciso_registered_tags = register_server_surface(context.server)


connector = Connector(
    instructions="CISO Assistant MCP Server",
    extra_registrations=(_register_legacy_surface,),
)
