"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { api, Dashboard, money, when } from "@/lib/api";

export default function DashboardPage() {
  const [data, setData] = useState<Dashboard | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    api<Dashboard>("/api/dashboard")
      .then(setData)
      .catch((err: Error) => setError(err.message));
  }, []);

  return (
    <>
      <h1>Dashboard</h1>
      <p className="lede">Open deals, pipeline value, and the latest follow-ups.</p>
      {error ? <p className="banner">{error}</p> : null}
      {data ? (
        <>
          <section className="grid">
            <article className="card">
              <p className="stat-label">Customers</p>
              <p className="stat-value">{data.customers}</p>
            </article>
            <article className="card">
              <p className="stat-label">Leads</p>
              <p className="stat-value">{data.leads}</p>
            </article>
            <article className="card">
              <p className="stat-label">Open deals</p>
              <p className="stat-value">{data.open_deals}</p>
            </article>
            <article className="card">
              <p className="stat-label">Pipeline</p>
              <p className="stat-value">{money(data.pipeline_value)}</p>
            </article>
          </section>
          <h2 className="section-title">Won so far: {money(data.won_value)}</h2>
          <section className="grid">
            {data.stages.map((stage) => (
              <article className="card" key={stage.stage}>
                <p className="stat-label">{stage.stage}</p>
                <p className="stat-value">{stage.count}</p>
                <p className="muted">{money(stage.amount)}</p>
              </article>
            ))}
          </section>
          <h2 className="section-title">Recent follow-ups</h2>
          <div className="card">
            <ul className="timeline">
              {data.recent.map((item) => (
                <li key={item.id}>
                  <span className={`badge ${item.kind}`}>{item.kind}</span>{" "}
                  <Link href={`/customers/${item.customer_id}`}>{item.customer_name}</Link>
                  <p>{item.body}</p>
                  <p className="muted">{when(item.created_at)}</p>
                </li>
              ))}
            </ul>
          </div>
        </>
      ) : null}
    </>
  );
}
