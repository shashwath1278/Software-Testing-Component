import sqlite3

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, field_validator

from app.db import get_db, now
from app.rules import clean_email, clean_name, clean_status

router = APIRouter(prefix="/api/customers", tags=["customers"])


class CustomerIn(BaseModel):
    name: str
    email: str = ""
    phone: str = ""
    company: str = ""
    status: str = "lead"

    @field_validator("name")
    @classmethod
    def name_required(cls, value: str) -> str:
        return clean_name(value)

    @field_validator("phone", "company")
    @classmethod
    def trim(cls, value: str) -> str:
        return value.strip()

    @field_validator("email")
    @classmethod
    def email_shape(cls, value: str) -> str:
        return clean_email(value)

    @field_validator("status")
    @classmethod
    def status_known(cls, value: str) -> str:
        return clean_status(value)


def _customer_or_404(conn: sqlite3.Connection, customer_id: int) -> sqlite3.Row:
    row = conn.execute("SELECT * FROM customers WHERE id = ?", (customer_id,)).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    return row


def _dump(row: sqlite3.Row, deal_count: int | None = None) -> dict:
    data = dict(row)
    if deal_count is not None:
        data["deal_count"] = deal_count
    return data


@router.get("")
def list_customers(q: str = "", db: sqlite3.Connection = Depends(get_db)):
    term = f"%{q.strip()}%"
    rows = db.execute(
        """
        SELECT c.*,
               (SELECT COUNT(*) FROM deals d WHERE d.customer_id = c.id) AS deal_count
        FROM customers c
        WHERE c.name LIKE ? OR c.company LIKE ? OR c.email LIKE ?
        ORDER BY c.created_at DESC, c.id DESC
        """,
        (term, term, term),
    ).fetchall()
    return [dict(row) for row in rows]


@router.post("", status_code=201)
def create_customer(body: CustomerIn, db: sqlite3.Connection = Depends(get_db)):
    cursor = db.execute(
        """
        INSERT INTO customers (name, email, phone, company, status, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (body.name, body.email, body.phone, body.company, body.status, now()),
    )
    row = _customer_or_404(db, cursor.lastrowid)
    return _dump(row, 0)


@router.get("/{customer_id}")
def get_customer(customer_id: int, db: sqlite3.Connection = Depends(get_db)):
    row = _customer_or_404(db, customer_id)
    deal_count = db.execute(
        "SELECT COUNT(*) AS n FROM deals WHERE customer_id = ?", (customer_id,)
    ).fetchone()["n"]
    return _dump(row, deal_count)


@router.put("/{customer_id}")
def update_customer(customer_id: int, body: CustomerIn, db: sqlite3.Connection = Depends(get_db)):
    _customer_or_404(db, customer_id)
    db.execute(
        """
        UPDATE customers
        SET name = ?, email = ?, phone = ?, company = ?, status = ?
        WHERE id = ?
        """,
        (body.name, body.email, body.phone, body.company, body.status, customer_id),
    )
    row = _customer_or_404(db, customer_id)
    deal_count = db.execute(
        "SELECT COUNT(*) AS n FROM deals WHERE customer_id = ?", (customer_id,)
    ).fetchone()["n"]
    return _dump(row, deal_count)


@router.delete("/{customer_id}", status_code=204)
def delete_customer(customer_id: int, db: sqlite3.Connection = Depends(get_db)):
    _customer_or_404(db, customer_id)
    db.execute("DELETE FROM customers WHERE id = ?", (customer_id,))
