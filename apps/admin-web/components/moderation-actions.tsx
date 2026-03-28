"use client";

import { useState } from "react";

import { API_BASE } from "../lib/api";

type Props = {
  trendId: string;
};

export function ModerationActions({ trendId }: Props) {
  const [notes, setNotes] = useState("");
  const [status, setStatus] = useState<string | null>(null);

  async function submit(action: "approve" | "reject") {
    const token = window.localStorage.getItem("trendlens_admin_token");
    if (!token) {
      setStatus("Log in first to moderate trends.");
      return;
    }
    const response = await fetch(`${API_BASE}/api/v1/trends/${trendId}/${action}`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`
      },
      body: JSON.stringify({ notes })
    });
    setStatus(response.ok ? `Trend ${action}d successfully.` : `Moderation failed (${response.status}).`);
  }

  return (
    <div className="rounded-[2rem] border border-orange-100 bg-white p-6 shadow-sm">
      <h3 className="font-semibold">Moderation actions</h3>
      <textarea
        value={notes}
        onChange={(event) => setNotes(event.target.value)}
        placeholder="Add reviewer notes"
        className="mt-4 min-h-28 w-full rounded-2xl border border-orange-100 p-3 outline-none ring-0"
      />
      <div className="mt-4 flex gap-3">
        <button
          onClick={() => void submit("approve")}
          className="rounded-full bg-pine px-4 py-2 text-sm font-semibold text-white"
        >
          Approve
        </button>
        <button
          onClick={() => void submit("reject")}
          className="rounded-full bg-slate-900 px-4 py-2 text-sm font-semibold text-white"
        >
          Reject
        </button>
      </div>
      {status ? <p className="mt-3 text-sm text-slate-600">{status}</p> : null}
    </div>
  );
}
