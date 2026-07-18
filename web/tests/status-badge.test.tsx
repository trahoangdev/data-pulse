import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";

import { StatusBadge } from "@/components/ui/status-badge";

describe("StatusBadge", () => {
  it("renders text in addition to semantic color", () => {
    render(<StatusBadge result="FAILED" />);
    expect(screen.getByText("Không đạt")).toBeInTheDocument();
  });
});
