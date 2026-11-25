import sqlite3
from datetime import datetime, timezone
from pathlib import Path

DB_PATH = Path(__file__).resolve().parents[1] / "data" / "crm.sqlite"

STATUSES = ("lead", "active", "inactive")
STAGES = ("new", "qualified", "proposal", "won", "lost")
ACTIVITY_KINDS = ("call", "email", "meeting", "note")


def now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def connect() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def get_db():
    conn = connect()
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db() -> None:
    conn = connect()
    try:
        _init_db(conn)
    finally:
        conn.close()


def _init_db(conn: sqlite3.Connection) -> None:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS customers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL DEFAULT '',
                phone TEXT NOT NULL DEFAULT '',
                company TEXT NOT NULL DEFAULT '',
                status TEXT NOT NULL DEFAULT 'lead',
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS deals (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_id INTEGER NOT NULL REFERENCES customers(id) ON DELETE CASCADE,
                title TEXT NOT NULL,
                amount REAL NOT NULL DEFAULT 0,
                stage TEXT NOT NULL DEFAULT 'new',
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS activities (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_id INTEGER NOT NULL REFERENCES customers(id) ON DELETE CASCADE,
                kind TEXT NOT NULL,
                body TEXT NOT NULL,
                created_at TEXT NOT NULL
            );
            """
        )
        count = conn.execute("SELECT COUNT(*) AS n FROM customers").fetchone()["n"]
        if count:
            return
        stamp = now()
        customers = [
            ("Meera Iyer", "meera@northwind.example", "9845011122", "Northwind Textiles", "active"),
            ("Arun Desai", "arun@lotus.example", "9845022233", "Lotus Clinics", "lead"),
            ("Helen Cho", "helen@paperlane.example", "9845033344", "Paperlane Studio", "active"),
            ("Yusuf Rahman", "yusuf@harbor.example", "9845044455", "Harbor Tools", "inactive"),
            ("Lina Berg", "lina@kite.example", "9845055566", "Kite & Co", "active"),
            ("Omar Haddad", "omar@brightline.example", "9845066677", "Brightline Schools", "lead"),
        ]
        conn.executemany(
            "INSERT INTO customers (name, email, phone, company, status, created_at) VALUES (?, ?, ?, ?, ?, ?)",
            [(*row, stamp) for row in customers],
        )
        deals = [
            (1, "Winter fabric order", 180000, "proposal"),
            (1, "Sample yardage", 12000, "won"),
            (2, "Clinic reminder rollout", 75000, "qualified"),
            (3, "Brand refresh retainer", 96000, "new"),
            (5, "Catalog reprint", 41000, "proposal"),
            (6, "Parent portal pilot", 54000, "new"),
            (4, "Tool crib restock", 22000, "lost"),
        ]
        conn.executemany(
            "INSERT INTO deals (customer_id, title, amount, stage, created_at) VALUES (?, ?, ?, ?, ?)",
            [(*row, stamp) for row in deals],
        )
        activities = [
            (1, "call", "Confirmed the winter order quantity and asked for a written quote."),
            (1, "email", "Sent the sample yardage invoice."),
            (2, "meeting", "Walked through the reminder rollout with the clinic manager."),
            (3, "note", "Waiting on brand colours before the retainer starts."),
            (5, "email", "Catalog page count is 48. Reprint quote requested."),
            (6, "call", "School wants a pilot for one campus first."),
        ]
        conn.executemany(
            "INSERT INTO activities (customer_id, kind, body, created_at) VALUES (?, ?, ?, ?)",
            [(*row, stamp) for row in activities],
        )
        conn.commit()
