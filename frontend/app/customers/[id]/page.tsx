"use client";

import Link from "next/link";
import { FormEvent, useEffect, useState } from "react";
import { useParams, useRouter } from "next/navigation";
import { Activity, api, Customer, Deal, money, when } from "@/lib/api";

export default function CustomerDetailPage() {
  const params = useParams<{ id: string }>();
  const router = useRouter();
  const id = params.id;
  const [customer, setCustomer] = useState<Customer | null>(null);
  const [deals, setDeals] = useState<Deal[]>([]);
  const [activities, setActivities] = useState<Activity[]>([]);
  const [error, setError] = useState("");
  const [deal, setDeal] = useState({ title: "", amount: "0", stage: "new" });
  const [note, setNote] = useState({ kind: "note", body: "" });

  function load() {
    return Promise.all([
      api<Customer>(`/api/customers/${id}`),
      api<Deal[]>("/api/deals"),
      api<Activity[]>(`/api/activities?customer_id=${id}`),
    ])
      .then(([person, allDeals, notes]) => {
        setCustomer(person);
        setDeals(allDeals.filter((item) => item.customer_id === Number(id)));
        setActivities(notes);
      })
      .catch((err: Error) => setError(err.message));
  }

  useEffect(() => {
    load();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [id]);

  async function onSave(event: FormEvent) {
    event.preventDefault();
    if (!customer) return;
    setError("");
    try {
      const saved = await api<Customer>(`/api/customers/${id}`, {
        method: "PUT",
        body: JSON.stringify({
          name: customer.name,
          email: customer.email,
          phone: customer.phone,
          company: customer.company,
          status: customer.status,
        }),
      });
      setCustomer(saved);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not update the customer");
    }
  }

  async function onDelete() {
    if (!window.confirm("Delete this customer and their deals and notes?")) return;
    await api(`/api/customers/${id}`, { method: "DELETE" });
    router.push("/customers");
  }

  async function onDeal(event: FormEvent) {
    event.preventDefault();
    setError("");
    try {
      await api("/api/deals", {
        method: "POST",
        body: JSON.stringify({
          customer_id: Number(id),
          title: deal.title,
          amount: Number(deal.amount),
          stage: deal.stage,
        }),
      });
      setDeal({ title: "", amount: "0", stage: "new" });
      await load();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not add the deal");
    }
  }

  async function onNote(event: FormEvent) {
    event.preventDefault();
    setError("");
    try {
      await api("/api/activities", {
        method: "POST",
        body: JSON.stringify({ customer_id: Number(id), kind: note.kind, body: note.body }),
      });
      setNote({ kind: "note", body: "" });
      await load();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not add the note");
    }
  }

  if (!customer && !error) return <p className="lede">Loading customer…</p>;

  return (
    <>
      <p className="muted">
        <Link href="/customers">Customers</Link>
      </p>
      <h1>{customer?.name || "Customer"}</h1>
      {error ? <p className="banner">{error}</p> : null}
      {customer ? (
        <div className="row">
          <form className="card grow" onSubmit={onSave}>
            <label htmlFor="name">Name</label>
            <input id="name" required value={customer.name} onChange={(event) => setCustomer({ ...customer, name: event.target.value })} />
            <label htmlFor="company">Company</label>
            <input id="company" value={customer.company} onChange={(event) => setCustomer({ ...customer, company: event.target.value })} />
            <label htmlFor="email">Email</label>
            <input id="email" value={customer.email} onChange={(event) => setCustomer({ ...customer, email: event.target.value })} />
            <label htmlFor="phone">Phone</label>
            <input id="phone" value={customer.phone} onChange={(event) => setCustomer({ ...customer, phone: event.target.value })} />
            <label htmlFor="status">Status</label>
            <select id="status" value={customer.status} onChange={(event) => setCustomer({ ...customer, status: event.target.value as Customer["status"] })}>
              <option value="lead">Lead</option>
              <option value="active">Active</option>
              <option value="inactive">Inactive</option>
            </select>
            <div className="actions">
              <button type="submit">Save changes</button>
              <button type="button" className="danger" onClick={onDelete}>
                Delete customer
              </button>
            </div>
          </form>
          <div className="side">
            <form className="card" onSubmit={onDeal}>
              <h2 className="section-title" style={{ marginTop: 0 }}>
                Add a deal
              </h2>
              <label htmlFor="title">Title</label>
              <input id="title" required value={deal.title} onChange={(event) => setDeal({ ...deal, title: event.target.value })} />
              <label htmlFor="amount">Amount (₹)</label>
              <input id="amount" type="number" min="0" step="1" value={deal.amount} onChange={(event) => setDeal({ ...deal, amount: event.target.value })} />
              <label htmlFor="stage">Stage</label>
              <select id="stage" value={deal.stage} onChange={(event) => setDeal({ ...deal, stage: event.target.value })}>
                <option value="new">New</option>
                <option value="qualified">Qualified</option>
                <option value="proposal">Proposal</option>
                <option value="won">Won</option>
                <option value="lost">Lost</option>
              </select>
              <div className="actions">
                <button type="submit">Add deal</button>
              </div>
            </form>
          </div>
        </div>
      ) : null}
      <h2 className="section-title">Deals</h2>
      <div className="card">
        <table>
          <thead>
            <tr>
              <th>Title</th>
              <th>Amount</th>
              <th>Stage</th>
            </tr>
          </thead>
          <tbody>
            {deals.map((item) => (
              <tr key={item.id}>
                <td>{item.title}</td>
                <td>{money(item.amount)}</td>
                <td>
                  <span className={`badge ${item.stage}`}>{item.stage}</span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
        {deals.length === 0 ? <p className="muted">No deals yet.</p> : null}
      </div>
      <h2 className="section-title">Follow-ups</h2>
      <form className="card" onSubmit={onNote}>
        <label htmlFor="kind">Kind</label>
        <select id="kind" value={note.kind} onChange={(event) => setNote({ ...note, kind: event.target.value })}>
          <option value="note">Note</option>
          <option value="call">Call</option>
          <option value="email">Email</option>
          <option value="meeting">Meeting</option>
        </select>
        <label htmlFor="body">What happened</label>
        <textarea id="body" required value={note.body} onChange={(event) => setNote({ ...note, body: event.target.value })} />
        <div className="actions">
          <button type="submit">Add follow-up</button>
        </div>
      </form>
      <ul className="timeline" style={{ marginTop: 16 }}>
        {activities.map((item) => (
          <li key={item.id}>
            <span className={`badge ${item.kind}`}>{item.kind}</span>
            <p>{item.body}</p>
            <p className="muted">{when(item.created_at)}</p>
          </li>
        ))}
      </ul>
    </>
  );
}
