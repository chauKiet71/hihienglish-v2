import { test, expect } from "@playwright/test";

for (const mobile of [false, true]) {
  test(`sentence navigation plays the destination audio (${mobile ? "mobile" : "desktop"})`, async ({ page }) => {
    if (mobile) await page.setViewportSize({ width: 390, height: 844 });
    await page.route("**/api/app/me", route => route.fulfill({ json: { user: null } }));
    await page.route("**/api/app/content-access", route => route.fulfill({ json: { access: {}, hasPro: false } }));
    await page.addInitScript(() => {
      const events: { kind: string; src: string }[] = [];
      Object.assign(window, { audioEvents: events });
      HTMLMediaElement.prototype.play = function () {
        events.push({ kind: "play", src: this.getAttribute("src") || "" });
        return Promise.resolve();
      };
      HTMLMediaElement.prototype.pause = function () {
        events.push({ kind: "pause", src: this.getAttribute("src") || "" });
      };
    });
    const plays = () => page.evaluate(() => (window as unknown as {
      audioEvents: { kind: string; src: string }[];
    }).audioEvents.filter(event => event.kind === "play").map(event => event.src));
    await page.goto("/lessons/a1/1");
    await page.locator(".topic-lesson-row").first().click();
    await expect(page.getByRole("button", { name: "Câu trước", exact: true })).toBeDisabled();
    await expect.poll(plays).toEqual(["/audio/lessons/a1-01-01-01.mp3"]);
    await page.getByRole("button", { name: "Câu tiếp theo", exact: true }).click();
    await expect.poll(plays).toEqual(["/audio/lessons/a1-01-01-01.mp3", "/audio/lessons/a1-01-01-02.mp3"]);
    await expect(page.getByRole("button", { name: "Nghe lại", exact: true })).toHaveAttribute("aria-pressed", "false");
    await expect(page.getByRole("button", { name: "Dừng nghe", exact: true })).toHaveCount(0);
    await page.getByRole("button", { name: "Câu trước", exact: true }).click();
    await expect.poll(plays).toEqual(["/audio/lessons/a1-01-01-01.mp3", "/audio/lessons/a1-01-01-02.mp3", "/audio/lessons/a1-01-01-01.mp3"]);
    await page.getByRole("button", { name: "Câu tiếp theo", exact: true }).click();
    await page.getByRole("button", { name: "Câu tiếp theo", exact: true }).click();
    await expect.poll(plays).toEqual([
      "/audio/lessons/a1-01-01-01.mp3",
      "/audio/lessons/a1-01-01-02.mp3", "/audio/lessons/a1-01-01-01.mp3",
      "/audio/lessons/a1-01-01-02.mp3", "/audio/lessons/a1-01-01-03.mp3",
    ]);
    await page.getByRole("button", { name: "Nghe lại", exact: true }).click();
    await page.getByRole("button", { name: "Dừng nghe", exact: true }).click();
    await expect(page.getByRole("button", { name: "Nghe lại", exact: true })).toBeVisible();
    const pauses = await page.evaluate(() => (window as unknown as {
      audioEvents: { kind: string; src: string }[];
    }).audioEvents.filter(event => event.kind === "pause").map(event => event.src));
    expect(pauses).toEqual(await plays());
    await page.getByRole("button", { name: "Về danh sách bài học" }).click();
    await page.locator(".topic-lesson-row").first().click();
    await expect.poll(async () => (await plays()).at(-1)).toBe("/audio/lessons/a1-01-01-03.mp3");
    await expect(page.getByRole("button", { name: "Nghe lại", exact: true })).toHaveAttribute("aria-pressed", "false");
  });
}
