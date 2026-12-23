"""Geospatial multi-agent system on Google ADK.

`agent` is imported lazily by ADK (`adk web`, `adk eval`) so the tool layer
stays testable without google-adk installed.
"""
import importlib.util

if importlib.util.find_spec("google") and importlib.util.find_spec("google.adk"):
    from . import agent  # noqa: F401
