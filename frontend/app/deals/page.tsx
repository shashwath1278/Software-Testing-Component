"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { api, Deal, money } from "@/lib/api";

const stages = ["", "new", "qualified", "proposal", "won", "lost"];

export default function DealsPage() {
  const [deals, setDeals] = useState<Deal[]>([]);
  const [stage, setStage] = useState("");
  const [error, setError] = useState("");

  function load(next = stage) {
    const path = next ? `/api/deals?stage=${next}` : "/api/deals";
    return api<Deal[]>(path)
      .then(setDeals)
      .catch((err: Error) => setError(err.message));
  }

  useEffect(() => {
    load("");
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  async function changeStage(deal: Deal, nextStage: string) {
    setError("");
    try {
      await api(`/api/deals/${deal.id}`, {
        method: "PUT",
        body: JSON.stringify({
          customer_id: deal.customer_id,
          title: deal.title,
          amount: deal.amount,
          stage: nextStage,
        }),
      });
      await load();
    } catch (err) {
      setError(err instanceof Error ? err.message : "Could not update the deal");
    }
  }

  async function remove(deal: Deal) {
    if (!window.confirm(`Delete “${deal.title}”?`)) return;
    await api(`/api/deals/${deal.id}`, { method: "DELETE" });
    await load();
  }

  return (
    <>
      <h1>Deals</h1>
      <p className="lede">Move a deal from first contact through won or lost.</p>
      {error ? <p className="banner">{error}</p> : null}
      <div className="filters">
        {stages.map((item) => (
          <button
            key={item || "all"}
            className={stage === item ? "on" : ""}
            type="button"
            onClick={() => {
              setStage(item);
              load(item);
            }}
          >
            {item || "All"}
          </button>
        ))}
      </div>
      <div className="card">
        <table>
          <thead>
            <tr>
              <th>Deal</th>
              <th>Customer</th>
              <th>Amount</th>
              <th>Stage</th>
              <th></th>
            </tr>
          </thead>
          <tbody>
            {deals.map((deal) => (
              <tr key={deal.id}>
                <td>{deal.title}</td>
                <td>
                  <Link href={`/customers/${deal.customer_id}`}>{deal.customer_name}</Link>
                  <div className="muted">{deal.customer_company}</div>
                </td>
                <td>{money(deal.amount)}</td>
                <td>
                  <select aria-label={`Stage for ${deal.title}`} value={deal.stage} onChange={(event) => changeStage(deal, event.target.value)}>
                    {stages.filter(Boolean).map((item) => (
                      <option key={item} value={item}>
                        {item}
                      </option>
                    ))}
                  </select>
                </td>
                <td>
                  <button type="button" className="ghost" onClick={() => remove(deal)}>
                    Delete
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
        {deals.length === 0 ? <p className="muted">No deals in this stage.</p> : null}
      </div>
    </>
  );
}
