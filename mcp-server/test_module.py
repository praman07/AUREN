#!/usr/bin/env python3
"""
AUREN MCP Server 模组测试脚本

测试模组的各种启动方式和功能。unittest discover 会收集本文件中的 TestCase；
也可直接运行: python test_module.py
"""

import os
import subprocess
import sys
import unittest
from pathlib import Path

MCP_SERVER_DIR = Path(__file__).resolve().parent

REQUIRED_FILES = [
    "__init__.py",
    "main.py",
    "run_server.py",
    "auren_mcp_server.py",
    "requirements.txt",
    "setup.py",
    "pyproject.toml",
    "README.md",
    "INSTALL.md",
    "LICENSE",
    "MANIFEST.in",
]


class ModuleIntegrationTest(unittest.TestCase):
    def test_imports(self):
        import mcp  # noqa: F401
        import requests  # noqa: F401
        import auren_mcp_server  # noqa: F401
        from auren_mcp_server import AURENClient, run  # noqa: F401
        import main  # noqa: F401

    def test_environment_optional_vars(self):
        os.getenv("AUREN_BASE_URL")
        os.getenv("AUREN_API_KEY")

    def test_client_creation(self):
        from auren_mcp_server import AURENClient

        base_url = os.getenv("AUREN_BASE_URL", "http://localhost:8080/api/v1")
        api_key = os.getenv("AUREN_API_KEY", "test_key")
        client = AURENClient(base_url, api_key)
        self.assertEqual(client.base_url, base_url)
        self.assertEqual(client.api_key, api_key)

    def test_required_files_exist(self):
        missing = [name for name in REQUIRED_FILES if not (MCP_SERVER_DIR / name).exists()]
        self.assertEqual(missing, [], f"Missing files: {missing}")

    def test_explicit_port_overrides_invalid_environment(self):
        from unittest.mock import patch
        from main import parse_arguments

        with patch.dict(os.environ, {"MCP_PORT": "invalid"}):
            with patch.object(sys, "argv", ["auren-mcp-server", "--port", "9123"]):
                self.assertEqual(parse_arguments().port, 9123)

    def test_main_help(self):
        result = subprocess.run(
            [sys.executable, "main.py", "--help"],
            capture_output=True,
            text=True,
            timeout=10,
            cwd=MCP_SERVER_DIR,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_preflight_rejects_incompatible_mcp(self):
        from types import ModuleType
        from unittest.mock import patch
        from main import check_dependencies

        modules = {"mcp": ModuleType("mcp"), "mcp.server": ModuleType("mcp.server")}
        with patch.dict(sys.modules, modules):
            self.assertFalse(check_dependencies())

    def test_main_check_only(self):
        result = subprocess.run(
            [sys.executable, "main.py", "--check-only"],
            capture_output=True,
            text=True,
            timeout=10,
            cwd=MCP_SERVER_DIR,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_wiki_tools(self):
        import auren_mcp_server

        client = auren_mcp_server.AURENClient("http://localhost:8080/api/v1", "test")
        for method in ["wiki_search", "wiki_read_page", "wiki_index_view"]:
            self.assertTrue(hasattr(client, method), f"AURENClient missing: {method}")
            self.assertTrue(callable(getattr(client, method)), f"{method} not callable")

    def test_pyproject_metadata(self):
        text = (MCP_SERVER_DIR / "pyproject.toml").read_text(encoding="utf-8")
        self.assertIn("tencent-auren-mcp", text)
        self.assertIn("auren-mcp-server", text)


if __name__ == "__main__":
    unittest.main(verbosity=2)
