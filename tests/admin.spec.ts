import { test, expect } from "@playwright/test";

test("Next.js serves the admin page in local preview mode", async ({ page }) => {
  await page.route("**/api/health", route => route.fulfill({ status: 503, contentType: "application/json", body: '{"error":"offline"}' }));
  await page.goto("/admin");
  await expect(page.getByRole("heading", { name: "Tổng quan" })).toBeVisible();
  await expect(page.getByText("Đang ở chế độ bản nháp")).toBeVisible();
});

test("existing VIP draft is shown and saved as Pro", async ({ page }) => {
  await page.addInitScript(() => {
    localStorage.setItem("hihi-admin-draft-v1", JSON.stringify({
      plans: [{ id: "legacy-plan", name: "VIP 1 tháng", months: 1, price: 0, discount: 0, active: false }],
      access: { "a1-01": "vip" },
    }));
  });
  await page.route("**/api/health", route => route.fulfill({ status: 503, contentType: "application/json", body: '{"error":"offline"}' }));
  await page.goto("/admin");
  await page.getByRole("button", { name: "Gói Pro" }).click();
  await expect(page.getByRole("heading", { name: "Pro 1 tháng" })).toBeVisible();
  await expect.poll(() => page.evaluate(() => JSON.parse(localStorage.getItem("hihi-admin-draft-v1") || "null"))).toMatchObject({
    plans: [{ name: "Pro 1 tháng", durationValue: 1, durationUnit: "month" }], access: { "a1-01": "pro" },
  });
});

test("preview plans support day, month, and year durations", async ({ page }) => {
  await page.route("**/api/health", route => route.fulfill({ status: 503, contentType: "application/json", body: '{"error":"offline"}' }));
  await page.goto("/admin");
  await page.getByRole("button", { name: "Gói Pro" }).click();

  for (const [name, value, unit, label] of [
    ["Pro tuần", "7", "day", "7 ngày sử dụng"],
    ["Pro tháng", "1", "month", "1 tháng sử dụng"],
    ["Pro năm", "2", "year", "2 năm sử dụng"],
  ] as const) {
    await page.getByRole("button", { name: "Tạo gói", exact: true }).click();
    await page.getByLabel("Tên gói").fill(name);
    await page.getByLabel("Thời lượng").fill(value);
    await page.getByLabel("Đơn vị").selectOption(unit);
    await page.getByRole("button", { name: "Lưu gói" }).click();
    await expect(page.locator(".admin-plan", { hasText: name })).toContainText(label);
  }

  await page.locator(".admin-plan", { hasText: "Pro tuần" }).getByRole("button", { name: "Chỉnh sửa" }).click();
  await page.getByLabel("Thời lượng").fill("14");
  await page.getByRole("button", { name: "Lưu gói" }).click();
  await expect(page.locator(".admin-plan", { hasText: "Pro tuần" })).toContainText("14 ngày sử dụng");
});
