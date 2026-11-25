# Customer Relationship Management (CRM) System

A small CRM for the software-testing assignment. It keeps customers, deals, and follow-ups on this machine. Nothing is sent to Supabase or any other hosted database.

| Part | Path | Address |
|---|---|---|
| Site | `frontend/` | http://127.0.0.1:3001 |
| API | `backend/` | http://127.0.0.1:8001 |
| API docs | FastAPI | http://127.0.0.1:8001/docs |
| Data | `backend/data/crm.sqlite` | created on first start |

The first start loads six sample customers so the dashboard is not empty. Adding, editing, and deleting from the site writes to that SQLite file. Deleting a customer also deletes that customer's deals and follow-ups.

## Run it

Two terminals, from `crm-system`.

Backend:

```powershell
cd backend
C:\Users\drspr\AppData\Local\Programs\Python\Python311\python.exe -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8001
```

Frontend:

```powershell
cd frontend
npm install
npm run dev
```

`npm run dev` serves Next.js on port 3001 so it does not collide with Student Hub on port 3000.

## What you can do

- Dashboard: customer count, leads, open deals, pipeline value, won value, and recent follow-ups.
- Customers: search, add, edit, delete.
- A customer page: change their details, add a deal, log a call, email, meeting, or note.
- Deals: filter by stage, move a deal between new, qualified, proposal, won, and lost, or delete it.

The testing portfolio for this application is `Software-Testing-Portfolio/`. It records the cases that were run on 25 November 2026.

This folder is separate from the Student Hub repository. Create the new Git repository inside `crm-system`, not in the parent folder.
