export const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8001";

export type Customer = {
  id: number;
  name: string;
  email: string;
  phone: string;
  company: string;
  status: "lead" | "active" | "inactive";
  created_at: string;
  deal_count?: number;
};

export type Deal = {
  id: number;
  customer_id: number;
  customer_name: string;
  customer_company: string;
  title: string;
  amount: number;
  stage: "new" | "qualified" | "proposal" | "won" | "lost";
  created_at: string;
};

export type Activity = {
  id: number;
  customer_id: number;
  customer_name: string;
  kind: "call" | "email" | "meeting" | "note";
  body: string;
  created_at: string;
};

export type Dashboard = {
  customers: number;
  leads: number;
  open_deals: number;
  pipeline_value: number;
  won_value: number;
  stages: { stage: string; count: number; amount: number }[];
  recent: Activity[];
};

export class ApiError extends Error {}

export async function api<T>(path: string, init?: RequestInit): Promise<T> {
  let response: Response;
  try {
    response = await fetch(`${API_URL}${path}`, {
      ...init,
      headers: {
        "Content-Type": "application/json",
        ...(init?.headers || {}),
      },
    });
  } catch {
    throw new ApiError(`Cannot reach the API at ${API_URL}. Start the backend, then refresh.`);
  }
  if (!response.ok) {
    let detail = response.statusText;
    try {
      const body = await response.json();
      if (typeof body.detail === "string") detail = body.detail;
      else if (Array.isArray(body.detail) && body.detail[0]?.msg) detail = body.detail[0].msg;
    } catch {
      /* keep status text */
    }
    throw new ApiError(detail);
  }
  if (response.status === 204) return undefined as T;
  return response.json();
}

export function money(value: number) {
  return new Intl.NumberFormat("en-IN", {
    style: "currency",
    currency: "INR",
    maximumFractionDigits: 0,
  }).format(value);
}

export function when(value: string) {
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) return value;
  return date.toLocaleString("en-IN", { dateStyle: "medium", timeStyle: "short" });
}
