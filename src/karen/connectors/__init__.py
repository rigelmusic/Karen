"""Data source connectors for Deep Research."""

from karen.connectors._stubs import (
    Attachment,
    BaseConnector,
    Document,
    SyncStatus,
)
from karen.connectors.store import KnowledgeStore

__all__ = ["Attachment", "BaseConnector", "Document", "KnowledgeStore", "SyncStatus"]

# Auto-register built-in connectors
import karen.connectors.obsidian  # noqa: F401

try:
    import karen.connectors.gmail  # noqa: F401
except ImportError:
    pass

try:
    import karen.connectors.gmail_imap  # noqa: F401
except ImportError:
    pass

try:
    import karen.connectors.gdrive  # noqa: F401
except ImportError:
    pass  # httpx may not be installed

try:
    import karen.connectors.notion  # noqa: F401
except ImportError:
    pass

try:
    import karen.connectors.granola  # noqa: F401
except ImportError:
    pass

try:
    import karen.connectors.gcontacts  # noqa: F401
except ImportError:
    pass

try:
    import karen.connectors.imessage  # noqa: F401
except ImportError:
    pass

try:
    import karen.connectors.apple_notes  # noqa: F401
except ImportError:
    pass

try:
    import karen.connectors.apple_music  # noqa: F401
except ImportError:
    pass

try:
    import karen.connectors.apple_contacts  # noqa: F401
except ImportError:
    pass

try:
    import karen.connectors.apple_calendar  # noqa: F401
except ImportError:
    pass

try:
    import karen.connectors.slack_connector  # noqa: F401
except ImportError:
    pass

try:
    import karen.connectors.outlook  # noqa: F401
except ImportError:
    pass

try:
    import karen.connectors.imap  # noqa: F401
except ImportError:
    pass

try:
    import karen.connectors.gcalendar  # noqa: F401
except ImportError:
    pass

try:
    import karen.connectors.dropbox  # noqa: F401
except ImportError:
    pass  # httpx may not be installed

try:
    import karen.connectors.whatsapp  # noqa: F401
except ImportError:
    pass

try:
    import karen.connectors.oura  # noqa: F401
except ImportError:
    pass

try:
    import karen.connectors.apple_health  # noqa: F401
except ImportError:
    pass

try:
    import karen.connectors.strava  # noqa: F401
except ImportError:
    pass

try:
    import karen.connectors.spotify  # noqa: F401
except ImportError:
    pass

try:
    import karen.connectors.google_tasks  # noqa: F401
except ImportError:
    pass

try:
    import karen.connectors.weather  # noqa: F401
except ImportError:
    pass

try:
    import karen.connectors.github_notifications  # noqa: F401
except ImportError:
    pass

try:
    import karen.connectors.hackernews  # noqa: F401
except ImportError:
    pass

try:
    import karen.connectors.news_rss  # noqa: F401
except ImportError:
    pass
