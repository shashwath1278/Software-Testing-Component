import sqlite3

from fastapi import APIRouter, Depends

from app.db import get_db

router = APIRouter(prefix="/api/dashboard", tags=["dashboard"])


@router.get("")
def dashboard(db: sqlite3.Connection = Depends(get_db)):
    counts = db.execute(
        """
        SELECT
          (SELECT COUNT(*) FROM customers) AS customers,
          (SELECT COUNT(*) FROM customers WHERE status = 'lead') AS leads,
          (SELECT COUNT(*) FROM deals WHERE stage NOT IN ('won', 'lost')) AS open_deals,
          (SELECT COALESCE(SUM(amount), 0) FROM deals WHERE stage NOT IN ('won', 'lost')) AS pipeline_value,
          (SELECT COALESCE(SUM(amount), 0) FROM deals WHERE stage = 'won') AS won_value
        """
    ).fetchone()
    stages = db.execute(
        """
        SELECT stage, COUNT(*) AS count, COALESCE(SUM(amount), 0) AS amount
        FROM deals
        GROUP BY stage
        """
    ).fetchall()
    recent = db.execute(
        """
        SELECT a.id, a.kind, a.body, a.created_at, a.customer_id, c.name AS customer_name
        FROM activities a
        JOIN customers c ON c.id = a.customer_id
        ORDER BY a.created_at DESC, a.id DESC
        LIMIT 6
        """
    ).fetchall()
    return {
        "customers": counts["customers"],
        "leads": counts["leads"],
        "open_deals": counts["open_deals"],
        "pipeline_value": counts["pipeline_value"],
        "won_value": counts["won_value"],
        "stages": [dict(row) for row in stages],
        "recent": [dict(row) for row in recent],
    }
