"""
Data layer: all SQLite access lives here.
Only this module talks to the database.
"""
import sqlite3
from pathlib import Path
from typing import List, Optional


def _get_connection(db_path: str):
    """Return a connection to the SQLite database."""
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row  # so we get dict-like rows
    return conn


def init_db(db_path: str) -> None:
    """Create the flags table if it doesn't exist."""
    conn = _get_connection(db_path)
    try:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS flags (
                name TEXT PRIMARY KEY,
                enabled INTEGER NOT NULL,
                description TEXT
            )
            """
        )
        conn.commit()
    finally:
        conn.close()


def get_flag(db_path: str, name: str) -> Optional[dict]:
    """Return one flag by name, or None if not found."""
    conn = _get_connection(db_path)
    try:
        row = conn.execute(
            "SELECT name, enabled, description FROM flags WHERE name = ?",
            (name,),
        ).fetchone()
        if row is None:
            return None
        return {"name": row["name"], "enabled": bool(row["enabled"]), "description": row["description"]}
    finally:
        conn.close()


def get_all_flags(db_path: str) -> List[dict]:
    """Return all flags."""
    conn = _get_connection(db_path)
    try:
        rows = conn.execute(
            "SELECT name, enabled, description FROM flags ORDER BY name"
        ).fetchall()
        return [
            {"name": r["name"], "enabled": bool(r["enabled"]), "description": r["description"]}
            for r in rows
        ]
    finally:
        conn.close()


def set_flag(db_path: str, name: str, enabled: bool, description: Optional[str] = None) -> dict:
    """Create or update a flag. Returns the flag as a dict."""
    conn = _get_connection(db_path)
    try:
        conn.execute(
            """
            INSERT INTO flags (name, enabled, description)
            VALUES (?, ?, ?)
            ON CONFLICT(name) DO UPDATE SET
                enabled = excluded.enabled,
                description = excluded.description
            """,
            (name, 1 if enabled else 0, description),
        )
        conn.commit()
        return {"name": name, "enabled": enabled, "description": description}
    finally:
        conn.close()
