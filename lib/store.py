"""
lib/store.py — In-memory generation storage.
Module-level dict persists across requests in the same process.
Lost on server restart — expected behavior (same as prototype).
"""
from lib.chaos import Generation

_store: dict[str, Generation] = {}


def put_generation(gen: Generation) -> None:
    _store[gen.id] = gen


def get_generation(gen_id: str) -> Generation | None:
    return _store.get(gen_id)


def delete_generation(gen_id: str) -> None:
    _store.pop(gen_id, None)


def store_size() -> int:
    return len(_store)
