import os
import json
import aiosqlite
from datetime import datetime
from config import settings

async def init_db():
    os.makedirs(os.path.dirname(settings.DB_PATH), exist_ok=True)
    async with aiosqlite.connect(settings.DB_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                topic TEXT NOT NULL,
                summary TEXT NOT NULL,
                sources TEXT NOT NULL,
                agent_log TEXT NOT NULL,
                critic_result TEXT,
                metrics TEXT,
                iterations INTEGER NOT NULL DEFAULT 1,
                output_format TEXT NOT NULL DEFAULT 'Standard',
                created_at TEXT NOT NULL
            )
        """)
        await db.commit()

async def save_session(topic: str, summary: str, sources: list, agent_log: list, critic_result: dict, metrics: dict, iterations: int, output_format: str) -> int:
    async with aiosqlite.connect(settings.DB_PATH) as db:
        cursor = await db.execute(
            "INSERT INTO sessions (topic, summary, sources, agent_log, critic_result, metrics, iterations, output_format, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (topic, summary, json.dumps(sources), json.dumps(agent_log), json.dumps(critic_result) if critic_result else None, json.dumps(metrics) if metrics else None, iterations, output_format, datetime.utcnow().isoformat())
        )
        await db.commit()
        return cursor.lastrowid

async def get_all_sessions() -> list[dict]:
    async with aiosqlite.connect(settings.DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute("SELECT * FROM sessions ORDER BY id DESC")
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]

async def get_session(session_id: int) -> dict:
    async with aiosqlite.connect(settings.DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute("SELECT * FROM sessions WHERE id = ?", (session_id,))
        row = await cursor.fetchone()
        if not row:
            return None
        data = dict(row)
        data['sources'] = json.loads(data['sources'])
        data['agent_log'] = json.loads(data['agent_log'])
        data['critic_result'] = json.loads(data['critic_result']) if data.get('critic_result') else None
        data['metrics'] = json.loads(data['metrics']) if data.get('metrics') else None
        return data

async def delete_session(session_id: int) -> bool:
    async with aiosqlite.connect(settings.DB_PATH) as db:
        cursor = await db.execute("DELETE FROM sessions WHERE id = ?", (session_id,))
        await db.commit()
        return cursor.rowcount > 0