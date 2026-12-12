"""Оформлено: перевірка оформлення студентських робіт."""

from pathlib import Path


def _stamp() -> dict[str, int]:
    package = Path(__file__).parent
    paths = (*package.rglob("*.py"), *package.parents[1].glob("rulesets/*.yaml"))
    return {str(path): path.stat().st_mtime_ns for path in paths}


_LOADED = _stamp()


def is_current() -> bool:
    """False when the sources or guides on disk changed after this package was imported."""
    return _stamp() == _LOADED
