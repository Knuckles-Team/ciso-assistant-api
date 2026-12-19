#!/usr/bin/python

import logging
import sys
from typing import Any, NamedTuple

from fastmcp import FastMCP
from fastmcp.utilities.logging import get_logger
from scion_sdk.config import load_config, setting
from scion_sdk.connector import build_server
from scion_sdk.connector_identity import connector_version
from scion_sdk.mcp.tool_surface import register_tool_surface

from ciso_assistant_api.api._operation_manifest import OPERATIONS
from ciso_assistant_api.auth import get_client
from ciso_assistant_api.linked_client import Api

__version__ = connector_version("ciso_assistant_api")


def _owner_approval(operation: dict[str, Any]) -> dict[str, Any]:
    """Flag a non-read operation whose name holds the ``merge`` token.

    scion-sdk refuses to serve such an operation unless its manifest entry sets
    ``owner_approval_required`` (SCION-SCM-R003.3).
    """
    name = str(operation.get("method") or operation.get("operation_id") or "")
    if operation.get("http") != "GET" and "merge" in name.split("_"):
        return {**operation, "owner_approval_required": True}
    return operation


# Redirect logging to stderr to prevent MCP stdout corruption
logger = get_logger(name="ciso_assistant_mcp")
logger.setLevel(logging.INFO)


def register_server_surface(mcp: FastMCP):
    """Register the existing API, ingestion and prompt surface unchanged."""
    # One central call registers one typed tool per OpenAPI operation (OPERATIONS)
    # plus the hand-written registrars in TOOL_REGISTRY.
    from ciso_assistant_api.mcp import TOOL_REGISTRY

    registered_tags = register_tool_surface(
        mcp,
        client_cls=Api,
        get_client=get_client,
        service="ciso-assistant-api",
        tool_registry=TOOL_REGISTRY,
        manifest=[_owner_approval(operation) for operation in OPERATIONS],
    )

    # Native KG ingestion: privacy-sanitized typed-node persistence. Raw evidence
    # attachments fail closed at the policy-controlled persistence boundary.
    from ciso_assistant_api.mcp.mcp_kg_ingest import register_kg_ingest_tools

    if setting("KG_INGESTTOOL", True):
        register_kg_ingest_tools(mcp)
        toggles = dict(getattr(mcp, "_condensed_tool_toggles", {}) or {})
        toggles["ciso_ingest"] = "KG_INGESTTOOL"
        mcp._condensed_tool_toggles = toggles

    # The one enforcement point of R006: every served tool's effect and closed
    # output schema is enforced here, after every registrar has run. A served
    # tool outside the declared table fails the build.
    from ciso_assistant_api import effects

    effects.enforce_served_effects(mcp)

    return registered_tags


class ServerComponents(NamedTuple):
    """Preserve the legacy startup tuple while naming its collaborators."""

    server: FastMCP[Any]
    args: Any
    middlewares: list[Any]
    registered_tags: Any


def get_mcp_instance(*, command_args=None) -> ServerComponents:
    """Build the declared SDK server after loading the legacy CLI configuration."""
    load_config()
    args, mcp = build_server("ciso_assistant_api", command_args=command_args)
    return ServerComponents(mcp, args, list(mcp.middleware), args._ciso_registered_tags)


def mcp_server():
    mcp, args, middlewares, registered_tags = get_mcp_instance()

    # Clean version announcement (stderr or logger preferred)
    print(f"CISO Assistant MCP v{__version__}", file=sys.stderr)
    print("\nStarting MCP Server", file=sys.stderr)
    print(f"  Transport: {args.transport.upper()}", file=sys.stderr)
    print(f"  Auth: {args.auth_type}", file=sys.stderr)
    print(f"  Dynamic Tags Loaded: {len(registered_tags)}", file=sys.stderr)

    if args.transport == "stdio":
        mcp.run(transport="stdio")
    elif args.transport == "streamable-http":
        mcp.run(transport="streamable-http", host=args.host, port=args.port)
    elif args.transport == "sse":
        mcp.run(transport="sse", host=args.host, port=args.port)
    else:
        logger.error(f"Invalid transport: {args.transport}")
        sys.exit(1)


if __name__ == "__main__":
    mcp_server()
