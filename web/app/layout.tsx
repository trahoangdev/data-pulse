import type { Metadata } from "next";
import { Barlow, IBM_Plex_Mono, Teko } from "next/font/google";
import type { ReactNode } from "react";

import { Providers } from "@/app/providers";
import { AppShell } from "@/components/shell/app-shell";

import "./globals.css";

const display = Teko({
  subsets: ["latin"],
  weight: ["500", "600"],
  variable: "--font-display",
  display: "swap",
});

const body = Barlow({
  subsets: ["latin", "vietnamese"],
  weight: ["400", "500", "600", "700"],
  variable: "--font-body",
  display: "swap",
});

const mono = IBM_Plex_Mono({
  subsets: ["latin", "vietnamese"],
  weight: ["400", "500", "600"],
  variable: "--font-mono",
  display: "swap",
});

export const metadata: Metadata = {
  title: {
    default: "DataPulse — Local data integrity",
    template: "%s — DataPulse",
  },
  description:
    "Local-first dashboard for dataset validation, comparisons and baselines.",
};

export default function RootLayout({ children }: Readonly<{ children: ReactNode }>) {
  return (
    <html
      className={`${display.variable} ${body.variable} ${mono.variable}`}
      lang="vi"
      suppressHydrationWarning
    >
      <body>
        <Providers>
          <AppShell>{children}</AppShell>
        </Providers>
      </body>
    </html>
  );
}
