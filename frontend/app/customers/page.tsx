"use client";

import Link from "next/link";
import { FormEvent, useEffect, useState } from "react";
import { api, Customer } from "@/lib/api";

const empty = { name: "", email: "", phone: "", company: "", status: "lead" };

export default function CustomersPage() {
  const [customers, setCustomers] = useState<Customer[]>([]);
  const [query, setQuery] = useState("");
  const [form, setForm] = useState(empty);
  const [error, setError] = useState("");
  const [saving, setSaving] = useState(false);

  function load(q = query) {
    const path = q.trim() ? `/api/customers?q=${encodeURIComponent(q.trim())}` : "/api/customers";
    return api<Customer[]>(path)
      .then(setCustomers)
      .catch((err: Error) => setError(err.message));
  }

  useEffect(() => {
    load("");
    // initial list only
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  async function onCreate(event: FormEvent) {
    event.preventDefault();
    setSaving(true);
    setError("");
    try {
      await api("/api/customers", { method: "POST", body: JSON.stringify(form) });
      setForm(empty);
      await load();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not save the customer");
    } finally {
      setSaving(false);
    }
  }

  return (
    <>
      <h1>Customers</h1>
      <p className="lede">People and companies you are working with.</p>
      {error ? <p className="banner">{error}</p> : null}
      <div className="row">
        <div className="grow">
          <form
            className="search"
            onSubmit={(event) => {
              event.preventDefault();
              load();
            }}
          >
            <input
              aria-label="Search customers"
              placeholder="Search name, company, or email"
              value={query}
              onChange={(event) => setQuery(event.target.value)}
            />
          </form>
          <div className="card">
            <table>
              <thead>
                <tr>
                  <th>Name</th>
                  <th>Company</th>
                  <th>Status</th>
                  <th>Deals</th>
                </tr>
              </thead>
              <tbody>
                {customers.map((customer) => (
                  <tr key={customer.id}>
                    <td>
                      <Link href={`/customers/${customer.id}`}>{customer.name}</Link>
                      <div className="muted">{customer.email}</div>
                    </td>
                    <td>{customer.company || "—"}</td>
                    <td>
                      <span className={`badge ${customer.status}`}>{customer.status}</span>
                    </td>
                    <td>{customer.deal_count ?? 0}</td>
                  </tr>
                ))}
              </tbody>
            </table>
            {customers.length === 0 ? <p className="muted">No customers match that search.</p> : null}
          </div>
        </div>
        <form className="card side" onSubmit={onCreate}>
          <h2 className="section-title" style={{ marginTop: 0 }}>
            Add a customer
          </h2>
          <label htmlFor="name">Name</label>
          <input id="name" required value={form.name} onChange={(event) => setForm({ ...form, name: event.target.value })} />
          <label htmlFor="company">Company</label>
          <input id="company" value={form.company} onChange={(event) => setForm({ ...form, company: event.target.value })} />
          <label htmlFor="email">Email</label>
          <input id="email" value={form.email} onChange={(event) => setForm({ ...form, email: event.target.value })} />
          <label htmlFor="phone">Phone</label>
          <input id="phone" value={form.phone} onChange={(event) => setForm({ ...form, phone: event.target.value })} />
          <label htmlFor="status">Status</label>
          <select id="status" value={form.status} onChange={(event) => setForm({ ...form, status: event.target.value })}>
            <option value="lead">Lead</option>
            <option value="active">Active</option>
            <option value="inactive">Inactive</option>
          </select>
          <div className="actions">
            <button type="submit" disabled={saving}>
              {saving ? "Saving…" : "Save customer"}
            </button>
          </div>
        </form>
      </div>
    </>
  );
}
