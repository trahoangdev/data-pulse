import type { ReactNode } from "react";

import { cn } from "@/lib/utils";

export function Metric({
  label,
  value,
  note,
  icon,
  accent = false,
}: {
  label: string;
  value: string;
  note: string;
  icon: ReactNode;
  accent?: boolean;
}) {
  return (
    <article
      className={cn(
        "metric-panel group relative overflow-hidden border border-[var(--line)] bg-[var(--surface)] p-5",
        accent && "metric-panel--accent",
      )}
    >
      <div className="flex items-start justify-between gap-4">
        <p className="font-mono text-[0.68rem] font-semibold uppercase tracking-[0.18em] text-[var(--text-muted)]">
          {label}
        </p>
        <span className="text-[var(--primary)] transition-transform duration-300 group-hover:rotate-6">
          {icon}
        </span>
      </div>
      <p className="mt-7 font-display text-5xl font-semibold leading-none tracking-[-0.025em] text-[var(--text)]">
        {value}
      </p>
      <p className="mt-2 text-sm text-[var(--text-muted)]">{note}</p>
    </article>
  );
}
