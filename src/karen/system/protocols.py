"""Structural protocols for substituting fakes in place of KarenSystem."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, List, Optional, Protocol

if TYPE_CHECKING:
    from karen.core.config import KarenConfig
    from karen.core.events import EventBus
    from karen.engine._stubs import InferenceEngine
    from karen.security.capabilities import CapabilityPolicy
    from karen.sessions.session import SessionStore
    from karen.tools._stubs import BaseTool
    from karen.tools.storage._stubs import MemoryBackend
    from karen.traces.collector import TraceCollector
    from karen.traces.store import TraceStore


class OrchestratorDeps(Protocol):
    """Minimum surface of KarenSystem that QueryOrchestrator depends on.

    Tests can satisfy this with a lightweight class — no need to construct
    the full KarenSystem dataclass or materialize every subsystem.
    """

    config: KarenConfig
    bus: EventBus
    engine: InferenceEngine
    engine_key: str
    model: str
    agent_name: str
    tools: List[BaseTool]
    memory_backend: Optional[MemoryBackend]
    capability_policy: Optional[CapabilityPolicy]
    rate_limiter: Optional[Any]
    session_store: Optional[SessionStore]
    trace_store: Optional[TraceStore]
    trace_collector: Optional[TraceCollector]  # written by _run_agent

    # Optional attribute (getattr with default) — declared for type clarity.
    _skill_few_shot_examples: Any
