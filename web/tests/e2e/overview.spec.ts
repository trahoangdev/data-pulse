import { expect, test } from "@playwright/test";

test("renders the operational overview", async ({ page }) => {
  await page.goto("/");
  await expect(
    page.getByRole("heading", { name: /Tín hiệu dữ liệu/i }),
  ).toBeVisible();
  await expect(page.getByRole("table")).toBeVisible();
});
