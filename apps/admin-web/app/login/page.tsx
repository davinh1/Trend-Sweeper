"use client";

import { useState } from "react";

import { API_BASE } from "../../lib/api";

export default function LoginPage() {
  const [email, setEmail] = useState("admin@trendlens.example.com");
  const [password, setPassword] = useState("changeme123");
  const [status, setStatus] = useState<string | null>(null);

  async function login() {
    const response = await fetch(`${API_BASE}/api/v1/auth/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email, password })
    });
    if (!response.ok) {
      setStatus("Login failed.");
      return;
    }
    const data = (await response.json()) as { access_token: string };
    window.localStorage.setItem("trendlens_admin_token", data.access_token);
    setStatus("Admin token saved in local storage.");
  }

  return (
    <section className="mx-auto max-w-xl rounded-[2rem] border border-orange-100 bg-white p-8 shadow-sm">
      <p className="text-xs uppercase tracking-[0.3em] text-orange-500">Admin Auth</p>
      <h2 className="mt-2 font-display text-3xl font-bold">Sign in for moderation actions</h2>
      <div className="mt-6 space-y-4">
        <input
          value={email}
          onChange={(event) => setEmail(event.target.value)}
          className="w-full rounded-2xl border border-orange-100 p-3"
        />
        <input
          type="password"
          value={password}
          onChange={(event) => setPassword(event.target.value)}
          className="w-full rounded-2xl border border-orange-100 p-3"
        />
        <button onClick={() => void login()} className="rounded-full bg-slate-900 px-5 py-3 text-white">
          Log in
        </button>
      </div>
      {status ? <p className="mt-4 text-sm text-slate-600">{status}</p> : null}
    </section>
  );
}
