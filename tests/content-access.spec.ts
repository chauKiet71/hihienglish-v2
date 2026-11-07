import { test, expect } from "@playwright/test";
test("saved Pro sentences cannot reveal answers or start review for guests", async ({ page }) => {
  await page.addInitScript(() => localStorage.setItem("hihi-english-v1", JSON.stringify({ saved: ["a1-01-01-01"] })));
  await page.route("**/api/app/me", route => route.fulfill({ json: { user: null } }));
  await page.route("**/api/app/content-access", route => route.fulfill({ json: { access: { "a1-01-01": "pro" }, hasPro: false } }));
  await page.goto("/");
  await page.getByRole("button", { name: "Yêu thích 1" }).click();
  await expect(page.getByRole("button", { name: "Hiện đáp án" })).toBeDisabled();
  await page.getByRole("button", { name: "Bắt đầu ôn" }).click();
  await expect(page.getByRole("heading", { name: "Gói Pro phù hợp với bạn" })).toBeVisible();
});
test("admin rule changes lock the lesson and revoke an already open practice", async ({ page }) => {
  let restricted = false;
  await page.route("**/api/app/me", route => route.fulfill({ json: { user: null } }));
  await page.route("**/api/app/content-access", route => route.fulfill({ json: { access: restricted ? { "a1-01-01": "pro" } : {}, hasPro: false } }));
  await page.goto("/");
  await page.getByRole("group", { name: "Chủ đề cấp độ A1" }).getByRole("button").first().click();
  await page.locator(".topic-lesson-row").first().click();
  await expect(page.locator(".word-inputs input").first()).toBeVisible();
  restricted = true;
  await page.evaluate(() => window.dispatchEvent(new Event("storage")));
  await expect(page.locator(".word-inputs input")).toHaveCount(0);
  await page.getByRole("button", { name: "Bài học", exact: true }).click();
  await page.getByRole("group", { name: "Chủ đề cấp độ A1" }).getByRole("button").first().click();
  await expect(page.locator(".topic-lesson-row").first()).toHaveAttribute("aria-label", /Bài học Pro/);
  await page.locator(".topic-lesson-row").first().click();
  await expect(page.getByRole("heading", { name: "Gói Pro phù hợp với bạn" })).toBeVisible();
});
test("active Pro can open restricted lessons", async ({ page }) => {
  await page.route("**/api/app/me", route => route.fulfill({ json: { user: null } }));
  await page.route("**/api/app/content-access", route => route.fulfill({ json: { access: { "a1-01-01": "pro" }, hasPro: true } }));
  await page.goto("/");
  await page.getByRole("group", { name: "Chủ đề cấp độ A1" }).getByRole("button").first().click();
  await page.locator(".topic-lesson-row").first().click();
  await expect(page.locator(".word-inputs input").first()).toBeVisible();
});
