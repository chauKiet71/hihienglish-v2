# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: account-display.spec.ts >> cached account is reconciled after expired-pro
- Location: tests\account-display.spec.ts:37:3

# Error details

```
Error: expect(locator).toBeVisible() failed

Locator: getByRole('button', { name: 'Mở trang Cá nhân' })
Expected: visible
Timeout: 5000ms
Error: element(s) not found

Call log:
  - Expect "toBeVisible" getByRole('button', { name: 'Mở trang Cá nhân' }) with timeout 5000ms
  - waiting for getByRole('button', { name: 'Mở trang Cá nhân' })

```

```yaml
- img
- heading "This page couldn’t load" [level=1]
- paragraph: Reload to try again, or go back.
- button "Reload"
- button "Back"
```

# Test source

```ts
  1  | import { test, expect } from "@playwright/test";
  2  | 
  3  | const user = { id: "cached-account", name: "Bạn Pro", email: "pro@example.com", hasPassword: true, study: null, avatarUrl: "/hihi-logo.png" };
  4  | const subscription = { planName: "Pro 1 năm", startsAt: "2026-01-01", endsAt: "2099-01-01" };
  5  | 
  6  | test("reload shows cached avatar and Pro before authentication completes", async ({ page }) => {
  7  |   let release!: () => void;
  8  |   let delay = false;
  9  |   const pending = new Promise<void>(resolve => { release = resolve; });
  10 |   let progressRequests = 0;
  11 |   await page.route("**/api/app/**", async route => {
  12 |     const path = new URL(route.request().url()).pathname;
  13 |     if (path.endsWith("/content-access")) return route.fulfill({ json: { hasPro: false, access: {} } });
  14 |     if (path.endsWith("/me")) {
  15 |       if (delay) await pending;
  16 |       return route.fulfill({ json: { user } });
  17 |     }
  18 |     if (path.endsWith("/progress")) progressRequests++;
  19 |     return route.fulfill({ json: path.endsWith("/pro") ? { subscription } : { ok: true } });
  20 |   });
  21 |   await page.goto("/");
  22 |   await expect(page.getByLabel("Trạng thái Pro đang hoạt động")).toBeVisible();
  23 |   await expect.poll(() => page.evaluate(() => localStorage.getItem("hihi-account-display"))).not.toBeNull();
  24 |   delay = true;
  25 |   progressRequests = 0;
  26 |   await page.reload();
  27 |   try {
  28 |     await expect(page.getByRole("button", { name: "Mở trang Cá nhân" })).toBeVisible();
  29 |     await expect(page.locator(".avatar img")).toHaveAttribute("src", user.avatarUrl);
  30 |     await expect(page.getByLabel("Trạng thái Pro đang hoạt động")).toBeVisible();
  31 |     await expect(page.locator(".header-login-button")).toHaveCount(0);
  32 |     await expect(page.getByLabel("Khám phá các gói Pro")).toHaveCount(0);
  33 |     expect(progressRequests).toBe(0);
  34 |   } finally { release(); }
  35 | });
  36 | 
  37 | for (const outcome of ["expired-session", "expired-pro", "offline"] as const) {
  38 |   test(`cached account is reconciled after ${outcome}`, async ({ page }) => {
  39 |     await page.addInitScript(({ user, subscription }) => {
  40 |       localStorage.setItem("hihi-account-display", JSON.stringify(user));
  41 |       localStorage.setItem(`hihi-pro:${user.id}`, JSON.stringify(subscription));
  42 |     }, { user, subscription });
  43 |     let release!: () => void;
  44 |     const pending = new Promise<void>(resolve => { release = resolve; });
  45 |     await page.route("**/api/app/**", async route => {
  46 |       const path = new URL(route.request().url()).pathname;
  47 |       if (path.endsWith("/content-access")) return route.fulfill({ json: { hasPro: false, access: {} } });
  48 |       if (path.endsWith("/me")) {
  49 |         await pending;
  50 |         if (outcome === "offline") return route.abort();
  51 |         return route.fulfill({ json: { user: outcome === "expired-session" ? null : user } });
  52 |       }
  53 |       return route.fulfill({ json: path.endsWith("/pro") ? { subscription: null } : { ok: true } });
  54 |     });
> 55 |     await page.goto("/");
     |                                                                            ^ Error: expect(locator).toBeVisible() failed
  56 |     try {
  57 |       await expect(page.getByRole("button", { name: "Mở trang Cá nhân" })).toBeVisible();
  58 |       await expect(page.getByLabel("Trạng thái Pro đang hoạt động")).toBeVisible();
  59 |     } finally { release(); }
  60 |     if (outcome === "expired-session") {
  61 |       await expect(page.locator(".header-login-button")).toBeVisible();
  62 |       await expect(page.getByLabel("Khám phá các gói Pro")).toBeVisible();
  63 |       await expect.poll(() => page.evaluate(() => localStorage.getItem("hihi-account-display"))).toBeNull();
  64 |       await expect.poll(() => page.evaluate(() => localStorage.getItem("hihi-pro:cached-account"))).toBeNull();
  65 |     } else if (outcome === "expired-pro") {
  66 |       await expect(page.getByLabel("Khám phá các gói Pro")).toBeVisible();
  67 |       await expect(page.getByRole("button", { name: "Mở trang Cá nhân" })).toBeVisible();
  68 |     } else {
  69 |       // The profile navigation unlocks once the failed background check finishes.
  70 |       await expect(page.locator(".main-nav").getByRole("button", { name: "Cá nhân", exact: true })).toBeEnabled();
  71 |       await expect(page.getByRole("button", { name: "Mở trang Cá nhân" })).toBeVisible();
  72 |       await expect(page.getByLabel("Trạng thái Pro đang hoạt động")).toBeVisible();
  73 |     }
  74 |   });
  75 | }
  76 | 
```