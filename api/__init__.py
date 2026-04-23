#!/usr/bin/env python3
"""
API package bootstrap.

Keep imports lazy to avoid side effects from dashboard/websocket modules during
basic API startup checks.
"""

API_TITLE = "GMAIL INFINITY FACTORY - QUANTUM API"
API_VERSION = "2026.∞"
API_DESCRIPTION = "Quantum Gmail Creation Factory API"

__all__ = ["API_TITLE", "API_VERSION", "API_DESCRIPTION"]

