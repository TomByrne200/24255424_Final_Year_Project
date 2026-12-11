"""Test setup: point the app at a throwaway SQLite file before it is imported."""
import os

os.environ["DATABASE_URL"] = "sqlite:///./test.db"
