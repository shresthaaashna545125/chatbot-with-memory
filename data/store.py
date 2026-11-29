import sqlite3
from config import DB_PATH
from datetime import datetime, timezone


class MemoryStore:
    def __init__(self, db_path=DB_PATH):
        self.conn = sqlite3.connect(db_path)
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS memories (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                text        TEXT NOT NULL,
                about   TEXT,   NOT NULL,
                created_at  TEXT NOT NULL,
                deleted     INTEGER NOT NULL DEFAULT 0
        );"""
        )

    def add_memory(self, text, about, created_at=None):
        if created_at is None:
            created_at = datetime.now(timezone.utc).isoformat()
        self.conn.execute(
            "INSERT INTO memories (text, about, created_at) VALUES (?, ?, ?)",
            (text, about, created_at),
        )

        self.conn.commit()
    def get_memories(self, id):
        cursor = self.conn.execute(
            "SELECT id, text, created_at FROM memories WHERE id = ? AND deleted = 0",
            (id,)
        )
        return cursor.fetchall() 
    def get_all_memories(self):
        cursor = self.conn.execute(
            "SELECT id, text, created_at FROM memories WHERE deleted = 0"
        )
        return cursor.fetchall()

    def delete_memory(self, memory_id):
        self.conn.execute(
            "UPDATE memories SET deleted = 1 WHERE id = ?", (memory_id,)
        )
        self.conn.commit()
    def close(self):
        self.conn.close()
