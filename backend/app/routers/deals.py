import sqlite3

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, field_validator

from app.db import get_db, now
from app.rules import STAGES, amount_allowed, clean_stage, clean_title

router = APIRouter(prefix="/api/deals", tags=["deals"])


class DealIn(BaseModel):
    customer_id: int
    title: str
    amount: float
    stage: str = "new"

    @field_validator("title")
    @classmethod
    def title_required(cls, value: str) -> str:
        return clean_title(value)

    @field_validator("amount")
    @classmethod
    def amount_non_negative(cls, value: float) -> float:
        if not amount_allowed(value):
            raise ValueError("Amount cannot be negative")
        return value

    @field_validator("stage")
    @classmethod
    def stage_known(cls, value: str) -> str:
        return clean_stage(value)


def _deal_query(where: str = "") -> str:
    return f"""
        SELECT d.*, c.name AS customer_name, c.company AS customer_company
        FROM deals d
        JOIN customers c ON c.id = d.customer_id
        {where}
        ORDER BY d.created_at DESC, d.id DESC
    """


@router.get("")
def list_deals(stage: str = "", db: sqlite3.Connection = Depends(get_db)):
    if stage:
        if stage not in STAGES:
            raise HTTPException(status_code=400, detail="Unknown stage")
        rows = db.execute(_deal_query("WHERE d.stage = ?"), (stage,)).fetchall()
    else:
        rows = db.execute(_deal_query()).fetchall()
    return [dict(row) for row in rows]


@router.post("", status_code=201)
def create_deal(body: DealIn, db: sqlite3.Connection = Depends(get_db)):
    owner = db.execute("SELECT id FROM customers WHERE id = ?", (body.customer_id,)).fetchone()
    if owner is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    cursor = db.execute(
        """
        INSERT INTO deals (customer_id, title, amount, stage, created_at)
        VALUES (?, ?, ?, ?, ?)
        """,
        (body.customer_id, body.title, body.amount, body.stage, now()),
    )
    row = db.execute(_deal_query("WHERE d.id = ?"), (cursor.lastrowid,)).fetchone()
    return dict(row)


@router.put("/{deal_id}")
def update_deal(deal_id: int, body: DealIn, db: sqlite3.Connection = Depends(get_db)):
    existing = db.execute("SELECT id FROM deals WHERE id = ?", (deal_id,)).fetchone()
    if existing is None:
        raise HTTPException(status_code=404, detail="Deal not found")
    owner = db.execute("SELECT id FROM customers WHERE id = ?", (body.customer_id,)).fetchone()
    if owner is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    db.execute(
        """
        UPDATE deals
        SET customer_id = ?, title = ?, amount = ?, stage = ?
        WHERE id = ?
        """,
        (body.customer_id, body.title, body.amount, body.stage, deal_id),
    )
    row = db.execute(_deal_query("WHERE d.id = ?"), (deal_id,)).fetchone()
    return dict(row)


@router.delete("/{deal_id}", status_code=204)
def delete_deal(deal_id: int, db: sqlite3.Connection = Depends(get_db)):
    existing = db.execute("SELECT id FROM deals WHERE id = ?", (deal_id,)).fetchone()
    if existing is None:
        raise HTTPException(status_code=404, detail="Deal not found")
    db.execute("DELETE FROM deals WHERE id = ?", (deal_id,))
