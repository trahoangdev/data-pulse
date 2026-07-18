import { cva, type VariantProps } from "class-variance-authority";
import type { ButtonHTMLAttributes } from "react";

import { cn } from "@/lib/utils";

const buttonVariants = cva(
  "inline-flex min-h-11 items-center justify-center gap-2 border text-sm font-semibold tracking-[0.02em] transition-[transform,background-color,color,border-color] duration-200 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-[var(--focus)] focus-visible:ring-offset-2 focus-visible:ring-offset-[var(--bg)] disabled:pointer-events-none disabled:opacity-45",
  {
    variants: {
      variant: {
        primary:
          "border-[var(--primary)] bg-[var(--primary)] px-4 text-[var(--primary-ink)] hover:-translate-y-0.5 hover:bg-[var(--primary-strong)]",
        secondary:
          "border-[var(--line-strong)] bg-[var(--surface)] px-4 text-[var(--text)] hover:-translate-y-0.5 hover:border-[var(--primary)]",
        ghost:
          "border-transparent bg-transparent px-3 text-[var(--text-muted)] hover:bg-[var(--surface-strong)] hover:text-[var(--text)]",
      },
      size: {
        default: "h-11",
        compact: "h-9 min-h-9 px-3 text-xs",
        icon: "size-11 min-h-11 p-0",
      },
    },
    defaultVariants: {
      variant: "primary",
      size: "default",
    },
  },
);

export type ButtonProps = ButtonHTMLAttributes<HTMLButtonElement> &
  VariantProps<typeof buttonVariants>;

export function Button({ className, variant, size, ...props }: ButtonProps) {
  return (
    <button
      className={cn(buttonVariants({ variant, size }), className)}
      {...props}
    />
  );
}
