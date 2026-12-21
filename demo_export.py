"""Download of exported files."""

from pathlib import Path

EXPORTS = Path("/srv/exports")


def read_export(name: str) -> bytes:
    """Return an exported file. The name comes from the URL."""
    return (EXPORTS / name).read_bytes()
