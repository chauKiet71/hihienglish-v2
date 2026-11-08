import { test, expect } from "@playwright/test";

const user = { id: "cached-account", name: "Bạn Pro", email: "pro@example.com", hasPassword: true, study: null, avatarUrl: "/hihi-logo.png" };
const subscription = { planName: "Pro 1 năm", startsAt: "2026-01-01", endsAt: "2099-01-01" };

test("reload shows cached avatar and Pro before authentication completes", async ({ page }) => {
  let release!: () => void;
  let delay = false;
  const pending = new Promise<void>(resolve => { release = resolve; });
  let progressRequests = 0;
  await page.route("**/api/app/**", async route => {
    const path = new URL(route.request().url()).pathname;
    if (path.endsWith("/content-access")) return route.fulfill({ json: { hasPro: false, access: {} } });
    if (path.endsWith("/me")) {
      if (delay) await pending;
      return route.fulfill({ json: { user } });
    }
    if (path.endsWith("/progress")) progressRequests++;
    return route.fulfill({ json: path.endsWith("/pro") ? { subscription } : { ok: true } });
  });
  await page.goto("/");
  await expect(page.getByLabel("Trạng thái Pro đang hoạt động")).toBeVisible();
  await expect.poll(() => page.evaluate(() => localStorage.getItem("hihi-account-display"))).not.toBeNull();
  delay = true;
  progressRequests = 0;
  await page.reload();
  try {
    await expect(page.getByRole("button", { name: "Mở trang Cá nhân" })).toBeVisible();
    await expect(page.locator(".avatar img")).toHaveAttribute("src", user.avatarUrl);
    await expect(page.getByLabel("Trạng thái Pro đang hoạt động")).toBeVisible();
    await expect(page.locator(".header-login-button")).toHaveCount(0);
    await expect(page.getByLabel("Khám phá các gói Pro")).toHaveCount(0);
    expect(progressRequests).toBe(0);
  } finally { release(); }
});

for (const outcome of ["expired-session", "expired-pro", "offline"] as const) {
  test(`cached account is reconciled after ${outcome}`, async ({ page }) => {
    await page.addInitScript(({ user, subscription }) => {
      localStorage.setItem("hihi-account-display", JSON.stringify(user));
      localStorage.setItem(`hihi-pro:${user.id}`, JSON.stringify(subscription));
    }, { user, subscription });
    let release!: () => void;
    const pending = new Promise<void>(resolve => { release = resolve; });
    await page.route("**/api/app/**", async route => {
      const path = new URL(route.request().url()).pathname;
      if (path.endsWith("/content-access")) return route.fulfill({ json: { hasPro: false, access: {} } });
      if (path.endsWith("/me")) {
        await pending;
        if (outcome === "offline") return route.abort();
        return route.fulfill({ json: { user: outcome === "expired-session" ? null : user } });
      }
      return route.fulfill({ json: path.endsWith("/pro") ? { subscription: null } : { ok: true } });
    });
    await page.goto("/");
    try {
      await expect(page.getByRole("button", { name: "Mở trang Cá nhân" })).toBeVisible();
      await expect(page.getByLabel("Trạng thái Pro đang hoạt động")).toBeVisible();
    } finally { release(); }
    if (outcome === "expired-session") {
      await expect(page.locator(".header-login-button")).toBeVisible();
      await expect(page.getByLabel("Khám phá các gói Pro")).toBeVisible();
      await expect.poll(() => page.evaluate(() => localStorage.getItem("hihi-account-display"))).toBeNull();
      await expect.poll(() => page.evaluate(() => localStorage.getItem("hihi-pro:cached-account"))).toBeNull();
    } else if (outcome === "expired-pro") {
      await expect(page.getByLabel("Khám phá các gói Pro")).toBeVisible();
      await expect(page.getByRole("button", { name: "Mở trang Cá nhân" })).toBeVisible();
    } else {
      // The profile navigation unlocks once the failed background check finishes.
      await expect(page.locator(".main-nav").getByRole("button", { name: "Cá nhân", exact: true })).toBeEnabled();
      await expect(page.getByRole("button", { name: "Mở trang Cá nhân" })).toBeVisible();
      await expect(page.getByLabel("Trạng thái Pro đang hoạt động")).toBeVisible();
    }
  });
}

test("logout clears the account and Pro display cache", async ({ page }) => {
  let loggedOut = false;
  await page.route("**/api/app/**", route => {
    const path = new URL(route.request().url()).pathname;
    if (path.endsWith("/logout")) loggedOut = true;
    const json = path.endsWith("/me") ? { user: loggedOut ? null : user }
      : path.endsWith("/pro") ? { subscription }
      : path.endsWith("/content-access") ? { hasPro: false, access: {} } : { ok: true };
    return route.fulfill({ json });
  });
  await page.goto("/profile");
  await expect(page.getByLabel("Trạng thái Pro đang hoạt động")).toBeVisible();
  await page.getByRole("button", { name: "Đăng xuất", exact: true }).click();
  await expect(page.locator(".header-login-button")).toBeVisible();
  expect(await page.evaluate(() => localStorage.getItem("hihi-account-display"))).toBeNull();
  expect(await page.evaluate(() => localStorage.getItem("hihi-pro:cached-account"))).toBeNull();
  await page.reload();
  await expect(page.locator(".header-login-button")).toBeVisible();
  await expect(page.getByLabel("Khám phá các gói Pro")).toBeVisible();
});

test("unavailable browser storage does not block login display", async ({ page }) => {
  await page.addInitScript(() => {
    Storage.prototype.getItem = () => { throw new Error("Storage blocked"); };
    Storage.prototype.setItem = () => { throw new Error("Storage blocked"); };
    Storage.prototype.removeItem = () => { throw new Error("Storage blocked"); };
  });
  await page.route("**/api/app/**", route => {
    const path = new URL(route.request().url()).pathname;
    return route.fulfill({ json: path.endsWith("/me") ? { user }
      : path.endsWith("/pro") ? { subscription }
      : path.endsWith("/content-access") ? { hasPro: false, access: {} } : { ok: true } });
  });
  await page.goto("/");
  await expect(page.getByRole("button", { name: "Mở trang Cá nhân" })).toBeVisible();
  await expect(page.getByLabel("Trạng thái Pro đang hoạt động")).toBeVisible();
});
