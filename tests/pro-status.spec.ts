import { test, expect } from "@playwright/test";

test("Pro card keeps its last subscription visible while rechecking", async ({ page }) => {
  const subscription = { planName: "Pro 1 năm", startsAt: "2026-01-01", endsAt: "2099-01-01" };
  await page.route("**/api/app/me", route => route.fulfill({ json: {
    user: { id: "pro-account", email: "pro@example.com", name: "Pro", hasPassword: true, study: null },
  } }));
  await page.route("**/api/app/pro", route => route.fulfill({ json: { subscription } }));
  await page.goto("/");
  await expect(page.getByLabel("Trạng thái Pro đang hoạt động")).toBeVisible();

  await page.route("**/api/app/pro", async route => {
    await new Promise(resolve => setTimeout(resolve, 3000));
    await route.fulfill({ json: { subscription } });
  });
  await page.reload();
  await expect(page.getByLabel("Trạng thái Pro đang hoạt động")).toBeVisible();
  await expect(page.getByText("Đang kiểm tra trạng thái Pro…")).toHaveCount(0);
  await expect(page.getByLabel("Khám phá các gói Pro")).toHaveCount(0);
});
