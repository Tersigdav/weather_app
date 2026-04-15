"""
Semplice sistema di caching in memoria.

Obiettivo:
- Evitare chiamate ripetute all'API per la stessa città in un breve intervallo.
- Dimostrare una funzionalità "avanzata" rispetto al minimo richiesto.
"""

from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Any, Dict, Optional


@dataclass
class CacheEntry:
    value: Any
    expires_at: datetime


class InMemoryCache:
    """
    Cache in memoria con scadenza per chiave.
    Non è thread-safe, ma sufficiente per una CLI semplice.
    """

    def __init__(self, ttl_seconds: int = 300) -> None:
        self._ttl = timedelta(seconds=ttl_seconds)
        self._store: Dict[str, CacheEntry] = {}

    def get(self, key: str) -> Optional[Any]:
        entry = self._store.get(key)
        if not entry:
            return None
        if datetime.utcnow() > entry.expires_at:
            # Scaduto
            del self._store[key]
            return None
        return entry.value

    def set(self, key: str, value: Any) -> None:
        self._store[key] = CacheEntry(
            value=value,
            expires_at=datetime.utcnow() + self._ttl,
        )
