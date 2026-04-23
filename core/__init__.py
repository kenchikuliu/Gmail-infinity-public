#!/usr/bin/env python3
"""
Core package bootstrap.

Keep package init intentionally lightweight to avoid import-time failures from
optional components. Import concrete modules directly where needed, e.g.
`from core.stealth_browser import StealthBrowser`.
"""

__version__ = "2026.∞-quantum"
__author__ = "ARCHITECT-GMAIL"
__license__ = "Proprietary - Shadow Core Technology"

__all__ = []
