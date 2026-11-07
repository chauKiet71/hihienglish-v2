import { test, expect } from "@playwright/test";

test("account dialog supports registration, verification and profile", async ({ page }) => {
  await page.route("**/api/app/**", async route => {
    const path = new URL(route.request().url()).pathname;
    const json = path.endsWith("/me") ? { user: null } : path.endsWith("/verify") ? { user: { id: "test", email: "ban@example.com", name: "Bạn Học", hasPassword: true, study: null } } : { ok: true };
    await route.fulfill({ status: 200, contentType: "application/json", body: JSON.stringify(json) });
  });
  await page.goto("/");
  await page.locator(".topbar").getByRole("button", { name: "Đăng nhập" }).click();
  await expect(page.getByRole("dialog", { name: "Chào mừng bạn trở lại" })).toBeVisible();
  await page.screenshot({ path: "docs/evidence/auth-login-desktop.png" });
  await page.getByRole("button", { name: "Đăng ký", exact: true }).click();
  await page.getByRole("textbox", { name: "Họ và tên" }).fill("Bạn Học");
  await page.getByRole("textbox", { name: "Email" }).fill("ban@example.com");
  await page.getByLabel("Mật khẩu", { exact: true }).fill("a-strong-password");
  await page.getByLabel("Xác nhận mật khẩu").fill("a-strong-password");
  await page.getByRole("button", { name: "Tạo tài khoản" }).click();
  await expect(page.getByRole("dialog", { name: "Kiểm tra hộp thư nhé" })).toBeVisible();
  await page.getByRole("textbox", { name: "Mã 6 số" }).fill("123456");
  await page.getByRole("button", { name: "Xác minh email" }).click();
  await expect(page.getByRole("button", { name: "Mở trang Cá nhân" })).toBeVisible();
  await page.getByRole("button", { name: "Mở trang Cá nhân" }).click();
  await expect(page.locator(".profile-identity")).toBeVisible();
});

test("mobile reset flow stays usable", async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.route("**/api/app/**", async route => {
    const path = new URL(route.request().url()).pathname;
    await route.fulfill({ status: 200, contentType: "application/json", body: JSON.stringify(path.endsWith("/me") ? { user: null } : { ok: true }) });
  });
  await page.goto("/");
  await page.locator(".topbar").getByRole("button", { name: "Đăng nhập" }).click();
  await page.screenshot({ path: "docs/evidence/auth-login-mobile.png" });
  await page.getByRole("button", { name: "Quên mật khẩu?" }).click();
  await page.getByRole("textbox", { name: "Email" }).fill("ban@example.com");
  await page.getByRole("button", { name: "Gửi mã qua email" }).click();
  await expect(page.getByRole("dialog", { name: "Tạo mật khẩu mới" })).toBeVisible();
  await page.screenshot({ path: "docs/evidence/auth-reset-mobile.png" });
  await page.getByRole("textbox", { name: "Mã 6 số" }).fill("123456");
  await page.getByLabel("Mật khẩu mới", { exact: true }).fill("a-new-password");
  await page.getByLabel("Xác nhận mật khẩu").fill("a-new-password");
  await page.getByRole("button", { name: "Đặt lại mật khẩu" }).click();
  await expect(page.getByRole("dialog", { name: "Mật khẩu đã đổi" })).toBeVisible();
  await expect(page.locator(".auth-dialog").evaluate(element => element.scrollWidth <= element.clientWidth)).resolves.toBe(true);
});

test("login shows pending and recoverable network error", async ({ page }) => {
  await page.route("**/api/app/me", route => route.fulfill({ status: 200, contentType: "application/json", body: '{"user":null}' }));
  await page.route("**/api/app/login", async route => {
    await new Promise(resolve => setTimeout(resolve, 400));
    await route.abort();
  });
  await page.goto("/");
  await page.locator(".topbar").getByRole("button", { name: "Đăng nhập" }).click();
  await page.getByRole("textbox", { name: "Email" }).fill("ban@example.com");
  await page.getByLabel("Mật khẩu", { exact: true }).fill("a-strong-password");
  await page.locator(".auth-dialog").getByRole("button", { name: "Đăng nhập", exact: true }).click();
  await expect(page.getByRole("button", { name: "Đang xử lý…" })).toBeDisabled();
  await expect(page.locator(".auth-dialog [role='alert']")).toContainText("Không thể kết nối máy chủ");
  await expect(page.locator(".auth-dialog").getByRole("button", { name: "Đăng nhập", exact: true })).toBeEnabled();
});

test("pending account progress is restored and retried after reload", async ({ page }) => {
  await page.addInitScript(() => {
    localStorage.setItem("hihi-english-account-account-a", JSON.stringify({
      study: { saved: [], completed: [], drafts: {}, positions: {}, days: ["2026-11-03"], sound: true, lastLesson: null },
      revision: "older-unsynced-save",
    }));
  });
  await page.route("**/api/app/me", route => route.fulfill({ status: 200, contentType: "application/json", body: JSON.stringify({ user: { id: "account-a", email: "a@example.com", name: "Bạn Học", hasPassword: true, study: null } }) }));
  const synced = page.waitForRequest(request => request.url().endsWith("/api/app/progress") && request.postDataJSON().study.days.includes("2026-11-03"));
  await page.route("**/api/app/progress", route => route.fulfill({ status: 200, contentType: "application/json", body: '{"ok":true}' }));
  await page.goto("/");
  await synced;
  await expect.poll(() => page.evaluate(() => localStorage.getItem("hihi-english-account-account-a"))).toBeNull();
});
