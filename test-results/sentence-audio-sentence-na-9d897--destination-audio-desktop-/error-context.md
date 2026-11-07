# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: sentence-audio.spec.ts >> sentence navigation plays the destination audio (desktop)
- Location: tests\sentence-audio.spec.ts:4:3

# Error details

```
Test timeout of 30000ms exceeded.
```

```
Error: locator.click: Test timeout of 30000ms exceeded.
Call log:
  - waiting for locator('.topic-lesson-row').first()

```

# Test source

```ts
  1  | import { test, expect } from "@playwright/test";
  2  | 
  3  | for (const mobile of [false, true]) {
  4  |   test(`sentence navigation plays the destination audio (${mobile ? "mobile" : "desktop"})`, async ({ page }) => {
  5  |     if (mobile) await page.setViewportSize({ width: 390, height: 844 });
  6  |     await page.route("**/api/app/me", route => route.fulfill({ json: { user: null } }));
  7  |     await page.route("**/api/app/content-access", route => route.fulfill({ json: { access: {}, hasPro: false } }));
  8  |     await page.addInitScript(() => {
  9  |       const events: { kind: string; src: string }[] = [];
  10 |       Object.assign(window, { audioEvents: events });
  11 |       HTMLMediaElement.prototype.play = function () {
  12 |         events.push({ kind: "play", src: this.getAttribute("src") || "" });
  13 |         return Promise.resolve();
  14 |       };
  15 |       HTMLMediaElement.prototype.pause = function () {
  16 |         events.push({ kind: "pause", src: this.getAttribute("src") || "" });
  17 |       };
  18 |     });
  19 |     const plays = () => page.evaluate(() => (window as unknown as {
  20 |       audioEvents: { kind: string; src: string }[];
  21 |     }).audioEvents.filter(event => event.kind === "play").map(event => event.src));
  22 |     await page.goto("/lessons/a1/1");
> 23 |     await page.locator(".topic-lesson-row").first().click();
     |                                                     ^ Error: locator.click: Test timeout of 30000ms exceeded.
  24 |     await expect(page.getByRole("button", { name: "Câu trước", exact: true })).toBeDisabled();
  25 |     expect(await plays()).toEqual([]);
  26 |     await page.getByRole("button", { name: "Câu tiếp theo", exact: true }).click();
  27 |     await expect.poll(plays).toEqual(["/audio/lessons/a1-01-01-02.mp3"]);
  28 |     await expect(page.getByRole("button", { name: "Nghe lại", exact: true })).toHaveAttribute("aria-pressed", "false");
  29 |     await expect(page.getByRole("button", { name: "Dừng nghe", exact: true })).toHaveCount(0);
  30 |     await page.getByRole("button", { name: "Câu trước", exact: true }).click();
  31 |     await expect.poll(plays).toEqual(["/audio/lessons/a1-01-01-02.mp3", "/audio/lessons/a1-01-01-01.mp3"]);
  32 |     await page.getByRole("button", { name: "Câu tiếp theo", exact: true }).click();
  33 |     await page.getByRole("button", { name: "Câu tiếp theo", exact: true }).click();
  34 |     await expect.poll(plays).toEqual([
  35 |       "/audio/lessons/a1-01-01-02.mp3", "/audio/lessons/a1-01-01-01.mp3",
  36 |       "/audio/lessons/a1-01-01-02.mp3", "/audio/lessons/a1-01-01-03.mp3",
  37 |     ]);
  38 |     await page.getByRole("button", { name: "Nghe lại", exact: true }).click();
  39 |     await page.getByRole("button", { name: "Dừng nghe", exact: true }).click();
  40 |     await expect(page.getByRole("button", { name: "Nghe lại", exact: true })).toBeVisible();
  41 |     const pauses = await page.evaluate(() => (window as unknown as {
  42 |       audioEvents: { kind: string; src: string }[];
  43 |     }).audioEvents.filter(event => event.kind === "pause").map(event => event.src));
  44 |     expect(pauses).toEqual(await plays());
  45 |   });
  46 | }
  47 | 
```