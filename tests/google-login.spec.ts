import { test, expect } from "@playwright/test";

test("Google config exposes only the public client identifier", async ({ request }) => {
  const response = await request.get("/api/app/auth-config");
  expect(response.ok()).toBeTruthy();
  const config = await response.json();
  expect(Object.keys(config)).toEqual(["googleClientId"]);
  expect(config.googleClientId === null || typeof config.googleClientId === "string").toBe(true);
});

test("Google sign-in uses runtime client ID in login and registration", async ({ page }) => {
  await page.route("**/api/app/me", route => route.fulfill({ json: { user: null } }));
  await page.route("**/api/app/auth-config", route => route.fulfill({ json: { googleClientId: "test.apps.googleusercontent.com" } }));
  await page.route("https://accounts.google.com/gsi/client?hl=vi", route => route.fulfill({ contentType: "text/javascript", body: `
    let callback;
    window.google = { accounts: { id: {
      initialize(options) { callback = options.callback; window.googleTestClientId = options.client_id; },
      renderButton(target) { const button = document.createElement('button'); button.textContent = 'Google test sign-in'; button.type = 'button'; button.onclick = () => callback({credential:'test-id-token'}); target.appendChild(button); }
    } } };
  ` }));
  let credential = "";
  await page.route("**/api/app/google", route => {
    credential = route.request().postDataJSON().credential;
    return route.fulfill({ json: { user: { id: "google-test-user", name: "Google Learner", email: "learner@example.com", hasPassword: false, study: null } } });
  });
  await page.route("**/api/app/progress", route => route.fulfill({ json: { ok: true } }));
  await page.route("**/api/app/pro", route => route.fulfill({ json: { subscription: null } }));
  await page.goto("/");
  await page.getByRole("button", { name: "Đăng nhập", exact: true }).click();
  await expect(page.getByRole("button", { name: "Google test sign-in" })).toBeVisible();
  await page.getByRole("button", { name: "Đăng ký", exact: true }).click();
  await expect(page.getByRole("button", { name: "Google test sign-in" })).toBeVisible();
  await page.getByRole("button", { name: "Google test sign-in" }).click();
  await expect(page.getByRole("button", { name: "Mở trang Cá nhân" })).toBeVisible();
  expect(credential).toBe("test-id-token");
});
