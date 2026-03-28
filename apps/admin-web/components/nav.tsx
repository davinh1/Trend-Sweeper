import Link from "next/link";

const links = [
  { href: "/", label: "Overview" },
  { href: "/trends", label: "Trend Feed" },
  { href: "/moderation", label: "Moderation" },
  { href: "/analytics", label: "Analytics" },
  { href: "/assets", label: "Assets" },
  { href: "/templates", label: "Templates" },
  { href: "/health", label: "Health" },
  { href: "/login", label: "Login" }
];

export function Nav() {
  return (
    <nav className="flex flex-wrap gap-3 rounded-full border border-orange-200 bg-white/80 p-2 shadow-sm backdrop-blur">
      {links.map((link) => (
        <Link
          key={link.href}
          href={link.href}
          className="rounded-full px-4 py-2 text-sm font-semibold text-slate-700 transition hover:bg-orange-100"
        >
          {link.label}
        </Link>
      ))}
    </nav>
  );
}
