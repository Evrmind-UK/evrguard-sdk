"""
EvrGuard Python SDK
====================
Policy enforcement for AI agents. Every action checked before it runs.

Quick start:

    from evrguard import EvrmindGuard

    guard = EvrmindGuard(api_url="https://api.evrmind.io")

    @guard.wrap_tool
    def execute_query(sql):
        return db.execute(sql)

This is the open-source integration layer. The proprietary verification
engine, compliance packs, and constitutional algorithms run on the hosted
EvrGuard API. See https://labs.evrmind.io for details.
"""

from .sdk import (
    EvrmindGuard,
    AsyncEvrmindGuard,
    EvrmindSteered,
    EvrmindBlocked,
    EvrmindAuthError,
)

__version__ = "0.1.1"
__all__ = [
    "EvrmindGuard",
    "AsyncEvrmindGuard",
    "EvrmindSteered",
    "EvrmindBlocked",
    "EvrmindAuthError",
    "__version__",
]
