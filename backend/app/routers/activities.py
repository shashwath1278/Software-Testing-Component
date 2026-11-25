import sqlite3

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, field_validator

from app.db import get_db, now
from app.rules import clean_body, clean_kind

router = APIRouter(prefix="/api/activities", tags=["activities"])


class ActivityIn(BaseModel):
    customer_id: int
    kind: str
    body: str

    @field_validator("kind")
    @classmethod
    def kind_known(cls, value: str) -> str:
        return clean_kind(value)

    @field_validator("body")
    @classmethod
    def body_required(cls, value: str) -> str:
        return clean_body(value)


@router.get("")
def list_activities(customer_id: int | None = None, db: sqlite3.Connection = Depends(get_db)):
    if customer_id is None:
        rows = db.execute(
            """
            SELECT a.*, c.name AS customer_name
            FROM activities a
            JOIN customers c ON c.id = a.customer_id
            ORDER BY a.created_at DESC, a.id DESC
            """
        ).fetchall()
    else:
        rows = db.execute(
            """
            SELECT a.*, c.name AS customer_name
            FROM activities a
            JOIN customers c ON c.id = a.customer_id
            WHERE a.customer_id = ?
            ORDER BY a.created_at DESC, a.id DESC
            """,
            (customer_id,),
        ).fetchall()
    return [dict(row) for row in rows]


@router.post("", status_code=201)
def create_activity(body: ActivityIn, db: sqlite3.Connection = Depends(get_db)):
    owner = db.execute(
        "SELECT name FROM customers WHERE id = ?", (body.customer_id,)
    ).fetchone()
    if owner is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    cursor = db.execute(
        """
        INSERT INTO activities (customer_id, kind, body, created_at)
        VALUES (?, ?, ?, ?)
        """,
        (body.customer_id, body.kind, body.body, now()),
    )
    row = db.execute(
        """
        SELECT a.*, c.name AS customer_name
        FROM activities a
        JOIN customers c ON c.id = a.customer_id
        WHERE a.id = ?
        """,
        (cursor.lastrowid,),
    ).fetchone()
    return dict(row)


@router.delete("/{activity_id}", status_code=204)
def delete_activity(activity_id: int, db: sqlite3.Connection = Depends(get_db)):
    existing = db.execute("SELECT id FROM activities WHERE id = ?", (activity_id,)).fetchone()
    if existing is None:
        raise HTTPException(status_code=404, detail="Activity not found")
    db.execute("DELETE FROM activities WHERE id = ?", (activity_id,))
