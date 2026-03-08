"""
Load configuration from environment so we don't hardcode paths.
"""
import os

# Default to ./flags.db so it works out of the box
DATABASE_PATH: str = os.environ.get("DATABASE_PATH", "flags.db")
