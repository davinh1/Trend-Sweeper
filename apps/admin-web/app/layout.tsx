import "./globals.css";

import type { Metadata } from "next";

import { Nav } from "../components/nav";

export const metadata: Metadata = {
  title: "TrendLens Admin",
  description: "Trend intelligence and Snap AR moderation console"
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <main className="mx-auto min-h-screen max-w-7xl px-6 py-8">
          <header className="mb-8 flex flex-col gap-4">
            <div className="flex items-end justify-between gap-4">
              <div>
                <p className="text-sm uppercase tracking-[0.3em] text-orange-500">TrendLens</p>
                <h1 className="font-display text-4xl font-bold text-slate-900">
                  Viral trend intelligence for reusable Snap AR packs
                </h1>
              </div>
            </div>
            <Nav />
          </header>
          {children}
        </main>
      </body>
    </html>
  );
}
