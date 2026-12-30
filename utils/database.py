"""Async SQLite database wrapper."""
import aiosqlite
import os


class Database:
    def __init__(self, db_path: str):
        self.db_path = db_path
        self.conn = None
        os.makedirs(os.path.dirname(db_path), exist_ok=True)

    async def connect(self):
        self.conn = await aiosqlite.connect(self.db_path)
        self.conn.row_factory = aiosqlite.Row
        await self._create_tables()

    async def _create_tables(self):
        await self.conn.executescript("""
            CREATE TABLE IF NOT EXISTS logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
                guild_id INTEGER, user_id INTEGER,
                action TEXT, details TEXT
            );
            CREATE TABLE IF NOT EXISTS cooldowns (
                user_id INTEGER PRIMARY KEY,
                command TEXT, expires_at TEXT
            );
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY, value TEXT
            );
        """)
        await self.conn.commit()

    async def execute(self, query: str, parameters=()):
        async with self.conn.execute(query, parameters) as cursor:
            await self.conn.commit()
            return cursor

    async def fetchone(self, query: str, parameters=()):
        async with self.conn.execute(query, parameters) as cursor:
            return await cursor.fetchone()

    async def fetchall(self, query: str, parameters=()):
        async with self.conn.execute(query, parameters) as cursor:
            return await cursor.fetchall()

    async def close(self):
        if self.conn:
            await self.conn.close()
