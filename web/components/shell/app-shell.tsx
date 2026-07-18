"use client";

import {
  Activity,
  Database,
  FileClock,
  Menu,
  PanelLeftClose,
  X,
} from "lucide-react";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { useState, type ReactNode } from "react";

import { SignalRail } from "@/components/shell/signal-rail";
import { ThemeToggle } from "@/components/shell/theme-toggle";
import { Button } from "@/components/ui/button";
import { cn } from "@/lib/utils";

const navigation = [
  { href: "/", label: "Tổng quan", icon: Activity },
  { href: "/datasets/", label: "Bộ dữ liệu", icon: Database },
  { href: "/run/?id=latest", label: "Lần chạy", icon: FileClock },
] as const;

export function AppShell({ children }: { children: ReactNode }) {
  const pathname = usePathname();
  const [open, setOpen] = useState(false);

  return (
    <div className="app-frame">
      <a className="skip-link" href="#main-content">
        Chuyển đến nội dung chính
      </a>
      <header className="mobile-header">
        <Link aria-label="DataPulse — Tổng quan" className="brand" href="/">
          <span aria-hidden="true" className="brand__mark">
            DP
          </span>
          <span>
            <strong>DATAPULSE</strong>
            <small>DATA INTEGRITY SYSTEM</small>
          </span>
        </Link>
        <Button
          aria-expanded={open}
          aria-label="Mở điều hướng"
          onClick={() => setOpen((value) => !value)}
          size="icon"
          variant="ghost"
        >
          {open ? <X aria-hidden="true" /> : <Menu aria-hidden="true" />}
        </Button>
      </header>

      <aside className={cn("sidebar", open && "sidebar--open")}>
        <div className="sidebar__head">
          <Link aria-label="DataPulse — Tổng quan" className="brand" href="/">
            <span aria-hidden="true" className="brand__mark">
              DP
            </span>
            <span>
              <strong>DATAPULSE</strong>
              <small>DATA INTEGRITY SYSTEM</small>
            </span>
          </Link>
          <PanelLeftClose
            aria-hidden="true"
            className="sidebar__technical-icon"
            size={17}
          />
        </div>

        <nav aria-label="Điều hướng chính" className="primary-nav">
          <p className="eyebrow">CONTROL ROOM</p>
          {navigation.map((item, index) => {
            const active =
              item.href === "/"
                ? pathname === "/"
                : pathname.startsWith(item.href.split("?")[0] ?? item.href);
            const Icon = item.icon;
            return (
              <Link
                aria-current={active ? "page" : undefined}
                className={cn("primary-nav__item", active && "is-active")}
                href={item.href}
                key={item.href}
                onClick={() => setOpen(false)}
              >
                <span className="primary-nav__number">
                  {String(index + 1).padStart(2, "0")}
                </span>
                <Icon aria-hidden="true" size={18} />
                <span>{item.label}</span>
              </Link>
            );
          })}
        </nav>

        <div className="sidebar__status">
          <span className="status-light" />
          <div>
            <strong>CORE CONNECTED</strong>
            <small>API v1 · LOCAL ONLY</small>
          </div>
        </div>
      </aside>

      <div className="workspace">
        <header className="topbar">
          <div>
            <span className="eyebrow">WORKSPACE / LOCAL</span>
            <p className="topbar__path">.datapulse / reports</p>
          </div>
          <div className="topbar__actions">
            <span className="topbar__time">SYNC 08:42:16</span>
            <ThemeToggle />
          </div>
        </header>
        <SignalRail />
        <main id="main-content">{children}</main>
      </div>
    </div>
  );
}
