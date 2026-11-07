import { test, expect } from "@playwright/test";

const plans = [
  { id: "day", name: "Pro 7 ngày", durationValue: 7, durationUnit: "day", price: 70000, discount: 0 },
  { id: "month", name: "Pro 1 tháng", durationValue: 1, durationUnit: "month", price: 120000, discount: 25 },
  { id: "year", name: "Pro 1 năm", durationValue: 1, durationUnit: "year", price: 1000000, discount: 0 },
];

test.beforeEach(async ({ page }) => {
  await page.route("**/api/app/me", route => route.fulfill({ json: { user: null } }));
});

test("guest can compare plans on a direct and navigated upgrade page", async ({ page }) => {
  await page.route("**/api/plans", route => route.fulfill({ json: { plans } }));
  await page.goto("/upgrade");
  await expect(page.getByRole("heading", { name: "Gói Pro phù hợp với bạn", level: 1 })).toBeVisible();
  await expect(page.getByRole("button", { name: /Pro 7 ngày/ })).toContainText("Thời hạn 7 ngày");
  await page.getByRole("button", { name: /Pro 1 tháng/ }).click();
  await expect(page.locator(".upgrade-summary")).toContainText("90.000 ₫");
  await page.locator(".upgrade-checkout").getByRole("button", { name: "Thanh toán" }).click();
  await expect(page.getByRole("dialog", { name: "Quét QR chuyển khoản" })).toContainText("Đăng nhập để tiếp tục");
  await page.getByRole("button", { name: "Đóng thông tin thanh toán" }).click();
  await expect(page.locator(".upgrade-intro, .upgrade-details")).toHaveCount(0);
  await page.getByRole("button", { name: "Bài học", exact: true }).click();
  await expect(page).toHaveURL("/");
  await expect(page.locator(".main-nav").getByRole("button", { name: "Nâng cấp Pro" })).toHaveCount(0);
  await page.locator(".sidebar-pro-card").getByRole("button", { name: "Nâng cấp ngay" }).click();
  await expect(page).toHaveURL("/upgrade");
});

test("signed-in learner receives a plan-specific QR and sees confirmation after payment", async ({ page }) => {
  const transferCode = "HIHI123456789A";
  const qr = `https://vietqr.app/img?bank=BIDV&acc=96247BG235&template=compact&amount=90000&des=${transferCode}&showinfo=true&holder=LE%20CHAU%20KIET&store=HIHIENGLISH`;
  let selectedPlan = "";
  let paid = false;
  await page.route("**/api/app/me", route => route.fulfill({ json: { user: { id: "learner-1", email: "learner@example.com", name: "Learner", hasPassword: true, study: null } } }));
  await page.route("**/api/app/pro", route => route.fulfill({ json: { subscription: paid ? { planName: "Pro 1 tháng", startsAt: "2026-11-03", endsAt: "2026-12-03" } : null } }));
  await page.route("**/api/app/progress", route => route.fulfill({ json: { ok: true } }));
  await page.route("**/api/app/payments", route => { selectedPlan = route.request().postDataJSON().planId; return route.fulfill({ json: { payment: { id: "mock-payment", status: "pending", amount: 90000, transferCode, planName: "Pro 1 tháng", durationValue: 1, durationUnit: "month", bank: "BIDV", account: "96247BG235", holder: "LE CHAU KIET", qrUrl: qr } } }); });
  await page.route("**/api/app/payments/mock-payment", route => { paid = true; return route.fulfill({ json: { payment: { id: "mock-payment", status: "paid" } } }); });
  await page.route("https://vietqr.app/img?**", route => route.fulfill({ contentType: "image/png", body: Buffer.from("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+/eXcAAAAASUVORK5CYII=", "base64") }));
  await page.route("**/api/plans", route => route.fulfill({ json: { plans } }));
  await page.goto("/upgrade");
  await page.getByRole("button", { name: /Pro 1 tháng/ }).click();
  await page.locator(".upgrade-checkout").getByRole("button", { name: "Thanh toán" }).click();
  const dialog = page.getByRole("dialog", { name: "Quét QR chuyển khoản" });
  await expect(dialog).toContainText("90.000 ₫");
  await expect(dialog).toContainText(transferCode);
  await expect(dialog.locator(".upgrade-payment-qr-image")).toHaveAttribute("src", qr);
  expect(selectedPlan).toBe("month");
  const successDialog = page.getByRole("dialog", { name: "Nâng cấp Pro thành công!" });
  await expect(successDialog.getByRole("heading", { name: "Nâng cấp Pro thành công!" })).toBeVisible({ timeout: 8000 });
  await successDialog.screenshot({ path: "docs/evidence/upgrade-payment-success.png" });
  await page.setViewportSize({ width: 375, height: 812 });
  await expect(successDialog).toBeInViewport();
  await successDialog.screenshot({ path: "docs/evidence/upgrade-payment-success-mobile.png" });
  await successDialog.getByRole("button", { name: "Bắt đầu trải nghiệm" }).click();
  await expect(page).toHaveURL("/");
  await page.setViewportSize({ width: 1440, height: 1000 });
  await expect(page.locator(".sidebar-pro-active")).toContainText("Pro của bạn đang hoạt động");
  await expect(page.locator(".sidebar-pro-card")).toHaveCount(0);
  await page.addStyleTag({ content: "nextjs-portal { display: none !important; }" });
  await page.locator(".sidebar-pro-active").screenshot({ path: "docs/evidence/sidebar-pro-active.png" });
});

test("an existing Pro subscription replaces the sidebar upgrade card on load", async ({ page }) => {
  await page.route("**/api/app/me", route => route.fulfill({ json: { user: { id: "learner-1", email: "learner@example.com", name: "Learner", hasPassword: true, study: null } } }));
  await page.route("**/api/app/pro", route => route.fulfill({ json: { subscription: { planName: "1 tháng", startsAt: "2026-11-04", endsAt: "2026-12-04" } } }));
  await page.goto("/");
  const card = page.getByLabel("Trạng thái Pro đang hoạt động");
  await expect(card).toContainText("Pro của bạn đang hoạt động");
  await expect(card).toContainText("1 tháng · Có hiệu lực đến 4/12/2026");
  await expect(page.locator(".sidebar-pro-card")).toHaveCount(0);
});

test("a failed Pro status request never shows an upgrade offer for an existing account", async ({ page }) => {
  await page.route("**/api/app/me", route => route.fulfill({ json: { user: { id: "learner-1", email: "learner@example.com", name: "Learner", hasPassword: true, study: null } } }));
  await page.route("**/api/app/pro", route => route.fulfill({ status: 503, json: { error: "offline" } }));
  await page.goto("/");
  await expect(page.locator(".sidebar-pro-active")).toContainText("Chưa kiểm tra được Pro");
  await expect(page.locator(".sidebar-pro-card")).toHaveCount(0);
  await page.route("**/api/app/pro", route => route.fulfill({ json: { subscription: { planName: "1 tháng", startsAt: "2026-11-04", endsAt: "2026-12-04" } } }));
  await page.getByRole("button", { name: "Thử lại" }).click();
  await expect(page.getByLabel("Trạng thái Pro đang hoạt động")).toContainText("Pro của bạn đang hoạt động");
});

test("upgrade page handles an unavailable plan service", async ({ page }) => {
  await page.route("**/api/plans", route => route.fulfill({ status: 503, json: { error: "offline" } }));
  await page.goto("/upgrade");
  await expect(page.locator(".upgrade-state[role='alert']")).toContainText("Chưa tải được danh sách gói");
  await page.route("**/api/plans", route => route.fulfill({ json: { plans: [] } }));
  await page.getByRole("button", { name: "Thử lại" }).click();
  await expect(page.getByText("Chưa có gói Pro đang mở.")).toBeVisible();
});

test("upgrade page fits a narrow phone viewport", async ({ page }) => {
  await page.setViewportSize({ width: 375, height: 812 });
  await page.route("**/api/plans", route => route.fulfill({ json: { plans } }));
  await page.goto("/upgrade");
  await expect(page.getByRole("heading", { name: "Gói Pro phù hợp với bạn" })).toBeVisible();
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBeTruthy();
});
