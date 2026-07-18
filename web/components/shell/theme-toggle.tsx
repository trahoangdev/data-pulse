"use client";

import { Moon, Sun } from "lucide-react";
import { useEffect, useState } from "react";

import { Button } from "@/components/ui/button";

type Theme = "light" | "dark";

export function ThemeToggle() {
  const [theme, setTheme] = useState<Theme>("light");

  useEffect(() => {
    const stored = window.localStorage.getItem("datapulse-theme");
    const nextTheme: Theme =
      stored === "dark" ||
      (stored === null &&
        window.matchMedia("(prefers-color-scheme: dark)").matches)
        ? "dark"
        : "light";
    document.documentElement.dataset.theme = nextTheme;
    window.setTimeout(() => setTheme(nextTheme), 0);
  }, []);

  function toggleTheme() {
    const nextTheme = theme === "light" ? "dark" : "light";
    setTheme(nextTheme);
    document.documentElement.dataset.theme = nextTheme;
    window.localStorage.setItem("datapulse-theme", nextTheme);
  }

  return (
    <Button
      aria-label={theme === "light" ? "Bật giao diện tối" : "Bật giao diện sáng"}
      onClick={toggleTheme}
      size="icon"
      type="button"
      variant="ghost"
    >
      {theme === "light" ? (
        <Moon aria-hidden="true" size={19} />
      ) : (
        <Sun aria-hidden="true" size={19} />
      )}
    </Button>
  );
}
