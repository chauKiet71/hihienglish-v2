import { expect, test } from "@playwright/test";

test("saved library filters by learning path, reveals answers, restores removed items and reviews", async ({ page }) => {
  await page.addInitScript(() => localStorage.setItem("hihi-english-v1", JSON.stringify({
    saved: ["a1-01-01-01", "a1-02-01-01", "a2-travel-1"],
  })));
  await page.goto("/");
  await page.getByRole("button", { name: "Yêu thích 3" }).click();
  await expect(page.getByRole("heading", { name: "Câu yêu thích" })).toBeVisible();
  await expect(page.getByRole("tab", { name: "Câu đã lưu 3" })).toHaveAttribute("aria-selected", "true");

  await page.getByRole("combobox", { name: "Lọc theo cấp độ" }).click();
  await page.getByRole("option", { name: "A1 · Khởi đầu" }).click();
  await expect(page.locator(".saved-library-results-head")).toContainText("2 / 3 câu");
  await page.getByRole("combobox", { name: "Lọc theo chủ đề" }).click();
  await page.getByRole("option", { name: "Chào hỏi và giới thiệu bản thân" }).click();
  await page.getByRole("combobox", { name: "Lọc theo bài học" }).click();
  await page.getByRole("option", { name: "Chào khi gặp mặt" }).click();
  await expect(page.locator(".saved-card")).toHaveCount(1);
  await expect(page.locator(".saved-card")).not.toContainText("Hello!");
  await page.getByRole("button", { name: "Hiện đáp án" }).click();
  await expect(page.locator(".saved-card")).toContainText("Hello!");

  await page.getByRole("button", { name: "Bỏ lưu: Xin chào!" }).click();
  await expect(page.locator(".saved-library-total")).toHaveText("2 câu");
  await page.getByRole("button", { name: "Hoàn tác" }).click();
  await expect(page.locator(".saved-library-total")).toHaveText("3 câu");
  await page.getByRole("combobox", { name: "Lọc theo cấp độ" }).click();
  await page.getByRole("option", { name: "A1 · Khởi đầu" }).click();
  await page.getByRole("button", { name: "Bắt đầu ôn" }).click();
  await expect(page.getByRole("heading", { level: 1 })).toContainText("Ôn một chút");
  await page.getByRole("button", { name: "Về trang Đã lưu" }).click();
  await expect(page.getByRole("combobox", { name: "Lọc theo cấp độ" })).toContainText("A1 · Khởi đầu");
});

test("saved library stays usable on a narrow phone", async ({ page }) => {
  await page.setViewportSize({ width: 360, height: 740 });
  await page.addInitScript(() => localStorage.setItem("hihi-english-v1", JSON.stringify({ saved: ["a1-01-01-01", "a1-02-01-01"] })));
  await page.goto("/");
  await page.getByRole("navigation", { name: "Điều hướng mobile" }).getByRole("button", { name: /Yêu thích/ }).click();
  await expect(page.getByRole("combobox", { name: "Lọc theo cấp độ" })).toBeVisible();
  await expect(page.getByRole("button", { name: "Bắt đầu ôn" })).toBeVisible();
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
  await page.screenshot({ path: "docs/evidence/saved-mobile.png", fullPage: true });
});

test("large saved topics reveal more sentences in batches", async ({ page }) => {
  await page.addInitScript(() => localStorage.setItem("hihi-english-v1", JSON.stringify({
    saved: [
      ...Array.from({ length: 20 }, (_, index) => `a1-01-01-${String(index + 1).padStart(2, "0")}`),
      ...Array.from({ length: 5 }, (_, index) => `a1-01-02-${String(index + 1).padStart(2, "0")}`),
    ],
  })));
  await page.goto("/");
  await page.getByRole("button", { name: "Yêu thích 25" }).click();
  await expect(page.locator(".saved-card")).toHaveCount(20);
  await page.getByRole("button", { name: "Xem thêm 5 câu" }).click();
  await expect(page.locator(".saved-card")).toHaveCount(25);
});

test("saved filter menu supports keyboard selection and Escape", async ({ page }) => {
  await page.addInitScript(() => localStorage.setItem("hihi-english-v1", JSON.stringify({ saved: ["a1-01-01-01", "a2-travel-1"] })));
  await page.goto("/");
  await page.getByRole("button", { name: "Yêu thích 2" }).click();
  const level = page.getByRole("combobox", { name: "Lọc theo cấp độ" });
  await level.focus();
  await level.press("Enter");
  await expect(page.getByRole("listbox", { name: "Lọc theo cấp độ" })).toBeVisible();
  await level.press("ArrowDown");
  await level.press("Enter");
  await expect(level).toContainText("A1 · Khởi đầu");
  await level.press("Enter");
  await level.press("Escape");
  await expect(page.getByRole("listbox", { name: "Lọc theo cấp độ" })).toHaveCount(0);
});
