# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: account-display.spec.ts >> reload shows cached avatar and Pro before authentication completes
- Location: tests\account-display.spec.ts:6:1

# Error details

```
Error: expect(locator).toBeVisible() failed

Locator: getByLabel('Trạng thái Pro đang hoạt động')
Expected: visible
Timeout: 5000ms
Error: element(s) not found

Call log:
  - Expect "toBeVisible" getByLabel('Trạng thái Pro đang hoạt động') with timeout 5000ms
  - waiting for getByLabel('Trạng thái Pro đang hoạt động')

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
  13 |     if (path.endsWith("/me")) {
  14 |       if (delay) await pending;
  15 |       return route.fulfill({ json: { user } });
  16 |     }
  17 |     if (path.endsWith("/progress")) progressRequests++;
  18 |     return route.fulfill({ json: path.endsWith("/pro") ? { subscription } : { ok: true } });
  19 |   });
  20 |   await page.goto("/");
> 21 |   await expect(page.getByLabel("Trạng thái Pro đang hoạt động")).toBeVisible();
     |                                                                  ^ Error: expect(locator).toBeVisible() failed
  22 |   await expect.poll(() => page.evaluate(() => localStorage.getItem("hihi-account-display"))).not.toBeNull();
  23 |   delay = true;
  24 |   progressRequests = 0;
  25 |   await page.reload();
  26 |   try {
  27 |     await expect(page.getByRole("button", { name: "Mở trang Cá nhân" })).toBeVisible();
  28 |     await expect(page.locator(".avatar img")).toHaveAttribute("src", user.avatarUrl);
  29 |     await expect(page.getByLabel("Trạng thái Pro đang hoạt động")).toBeVisible();
  30 |     await expect(page.locator(".header-login-button")).toHaveCount(0);
  31 |     await expect(page.getByLabel("Khám phá các gói Pro")).toHaveCount(0);
  32 |     expect(progressRequests).toBe(0);
  33 |   } finally { release(); }
  34 | });
  35 | 
  36 | for (const outcome of ["expired-session", "expired-pro", "offline"] as const) {
  37 |   test(`cached account is reconciled after ${outcome}`, async ({ page }) => {
  38 |     await page.addInitScript(({ user, subscription }) => {
  39 |       localStorage.setItem("hihi-account-display", JSON.stringify(user));
  40 |       localStorage.setItem(`hihi-pro:${user.id}`, JSON.stringify(subscription));
  41 |     }, { user, subscription });
  42 |     let release!: () => void;
  43 |     const pending = new Promise<void>(resolve => { release = resolve; });
  44 |     await page.route("**/api/app/**", async route => {
  45 |       const path = new URL(route.request().url()).pathname;
  46 |       if (path.endsWith("/me")) {
  47 |         await pending;
  48 |         if (outcome === "offline") return route.abort();
  49 |         return route.fulfill({ json: { user: outcome === "expired-session" ? null : user } });
  50 |       }
  51 |       return route.fulfill({ json: path.endsWith("/pro") ? { subscription: null } : { ok: true } });
  52 |     });
  53 |     await page.goto("/");
  54 |     try {
  55 |       await expect(page.getByRole("button", { name: "Mở trang Cá nhân" })).toBeVisible();
  56 |       await expect(page.getByLabel("Trạng thái Pro đang hoạt động")).toBeVisible();
  57 |     } finally { release(); }
  58 |     if (outcome === "expired-session") {
  59 |       await expect(page.locator(".header-login-button")).toBeVisible();
  60 |       await expect(page.getByLabel("Khám phá các gói Pro")).toBeVisible();
  61 |       await expect.poll(() => page.evaluate(() => localStorage.getItem("hihi-account-display"))).toBeNull();
  62 |       await expect.poll(() => page.evaluate(() => localStorage.getItem("hihi-pro:cached-account"))).toBeNull();
  63 |     } else if (outcome === "expired-pro") {
  64 |       await expect(page.getByLabel("Khám phá các gói Pro")).toBeVisible();
  65 |       await expect(page.getByRole("button", { name: "Mở trang Cá nhân" })).toBeVisible();
  66 |     } else {
  67 |       // The profile navigation unlocks once the failed background check finishes.
  68 |       await expect(page.locator(".main-nav").getByRole("button", { name: "Cá nhân", exact: true })).toBeEnabled();
  69 |       await expect(page.getByRole("button", { name: "Mở trang Cá nhân" })).toBeVisible();
  70 |       await expect(page.getByLabel("Trạng thái Pro đang hoạt động")).toBeVisible();
  71 |     }
  72 |   });
  73 | }
  74 | 
```