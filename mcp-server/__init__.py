#!/usr/bin/env python3
"""
AUREN MCP Server Package

A Model Context Protocol server that provides access to the AUREN knowledge management API.
"""

__version__ = "1.1.1"
__author__ = "AUREN Team"
__description__ = "AUREN MCP Server - Model Context Protocol server for AUREN API"

from auren_mcp_server import AURENClient, run

__all__ = ["AURENClient", "run"]
