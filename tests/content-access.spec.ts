import { test, expect } from "@playwright/test";
for (const hasPro of [false, true]) {
  test(`topic Pro badge is ${hasPro ? "hidden for Pro accounts" : "visible for free accounts"}`, async ({ page }) => {
    await page.route("**/api/app/me", route => route.fulfill({ json: { user: { id: "badge-user", name: "Learner", email: "learner@example.com", study: null } } }));
    await page.route("**/api/app/progress", route => route.fulfill({ json: { ok: true } }));
    await page.route("**/api/app/content-access", route => route.fulfill({ json: { access: { "topic-A1-1": "pro" }, hasPro } }));
    await page.goto("/");
    const topic = page.getByRole("group", { name: "Chủ đề cấp độ A1" }).getByRole("button").first();
    await expect(topic).toBeVisible();
    await expect(topic.locator(".topic-pro-badge")).toHaveCount(hasPro ? 0 : 1);
  });
}
test("topic Pro applies to every lesson even if a sentence has a free override", async ({ page }) => {
  await page.route("**/api/app/me", route => route.fulfill({ json: { user: null } }));
  await page.route("**/api/app/content-access", route => route.fulfill({ json: { access: { "topic-A1-1": "pro", "a1-01-01-01": "free" }, hasPro: false } }));
  await page.goto("/lessons/a1/1");
  const rows = page.locator(".topic-lesson-row");
  await expect(rows).toHaveCount(15);
  await expect(page.locator(".topic-lesson-pro")).toHaveCount(15);
  await rows.first().click();
  await expect(page.getByRole("dialog", { name: "Mở khóa bài học Pro" })).toBeVisible();
});
test("mobile Pro notice closes with Escape and returns focus to the lesson", async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await page.route("**/api/app/me", route => route.fulfill({ json: { user: null } }));
  await page.route("**/api/app/content-access", route => route.fulfill({ json: { access: { "a1-01-01": "pro" }, hasPro: false } }));
  await page.goto("/lessons/a1/1");
  const lesson = page.locator(".topic-lesson-row").first();
  await lesson.click();
  const dialog = page.getByRole("dialog", { name: "Mở khóa bài học Pro" });
  await expect(dialog).toBeVisible();
  await expect(page.getByRole("button", { name: "Nâng cấp ngay", exact: true })).toBeFocused();
  expect(await dialog.evaluate(element => element.scrollWidth <= element.clientWidth)).toBe(true);
  await page.screenshot({ path: "docs/evidence/pro-required-mobile.png" });
  await page.keyboard.press("Escape");
  await expect(dialog).toHaveCount(0);
  await expect(lesson).toBeFocused();
});
test("saved Pro sentences cannot reveal answers or start review for guests", async ({ page }) => {
  await page.addInitScript(() => localStorage.setItem("hihi-english-v1", JSON.stringify({ saved: ["a1-01-01-01"] })));
  await page.route("**/api/app/me", route => route.fulfill({ json: { user: null } }));
  await page.route("**/api/app/content-access", route => route.fulfill({ json: { access: { "a1-01-01": "pro" }, hasPro: false } }));
  await page.goto("/");
  await page.getByRole("button", { name: "Yêu thích 1" }).click();
  await expect(page.getByRole("button", { name: "Hiện đáp án" })).toBeDisabled();
  await page.getByRole("button", { name: "Bắt đầu ôn" }).click();
  await expect(page.getByRole("dialog", { name: "Mở khóa bài học Pro" })).toBeVisible();
  await page.getByRole("dialog", { name: "Mở khóa bài học Pro" }).getByRole("button", { name: "Nâng cấp ngay", exact: true }).click();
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
  await expect(page.getByRole("dialog", { name: "Mở khóa bài học Pro" })).toBeVisible();
  await page.getByRole("dialog", { name: "Mở khóa bài học Pro" }).getByRole("button", { name: "Nâng cấp ngay", exact: true }).click();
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
