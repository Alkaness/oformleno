"""Оформлено: перевірка оформлення студентських робіт."""

from pathlib import Path


def _stamp() -> dict[str, int]:
    return {str(path): path.stat().st_mtime_ns for path in Path(__file__).parent.rglob("*.py")}


_LOADED = _stamp()


def is_current() -> bool:
    """False when the sources on disk changed after this package was imported."""
    return _stamp() == _LOADED
