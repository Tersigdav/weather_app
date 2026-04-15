from datetime import datetime, timedelta
from weather_app.cache import InMemoryCache, CacheEntry


def test_cache_set_and_get():
    cache = InMemoryCache(ttl_seconds=60)
    cache.set("foo", 123)
    assert cache.get("foo") == 123


def test_cache_expiration():
    cache = InMemoryCache(ttl_seconds=0)
    # Inseriamo manualmente una entry già scaduta
    cache._store["bar"] = CacheEntry(value=456, expires_at=datetime.utcnow() - timedelta(seconds=1))
    assert cache.get("bar") is None

