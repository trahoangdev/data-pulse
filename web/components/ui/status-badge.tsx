import {
  CircleAlert,
  CircleCheck,
  CircleX,
  type LucideIcon,
  ShieldAlert,
} from "lucide-react";

import { cn } from "@/lib/utils";
import type { RunResult } from "@/lib/api/types";

const config: Record<
  RunResult,
  { icon: LucideIcon; label: string; className: string }
> = {
  PASSED: {
    icon: CircleCheck,
    label: "Đạt",
    className: "border-[var(--success)] text-[var(--success)]",
  },
  FAILED: {
    icon: CircleAlert,
    label: "Không đạt",
    className: "border-[var(--danger)] text-[var(--danger)]",
  },
  FATAL: {
    icon: CircleX,
    label: "Dừng nghiêm trọng",
    className: "border-[var(--fatal)] text-[var(--fatal)]",
  },
  INTERNAL_ERROR: {
    icon: ShieldAlert,
    label: "Lỗi hệ thống",
    className: "border-[var(--fatal)] text-[var(--fatal)]",
  },
};

export function StatusBadge({
  result,
  className,
}: {
  result: RunResult;
  className?: string;
}) {
  const item = config[result];
  const Icon = item.icon;

  return (
    <span
      className={cn(
        "inline-flex min-h-8 items-center gap-2 border bg-[var(--surface)] px-2.5 font-mono text-[0.7rem] font-semibold uppercase tracking-[0.12em]",
        item.className,
        className,
      )}
    >
      <Icon aria-hidden="true" size={14} strokeWidth={2.2} />
      {item.label}
    </span>
  );
}
