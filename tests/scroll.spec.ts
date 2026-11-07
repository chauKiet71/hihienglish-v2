import { test, expect } from "@playwright/test";

test("Pro card stays at the bottom of a tall sidebar and opens upgrade", async ({ page }) => {
  await page.setViewportSize({ width: 1280, height: 900 });
  await page.goto("/");
  const sidebar = page.locator(".sidebar");
  const card = page.locator(".sidebar-pro-card");
  await expect(card).toBeInViewport();
  const sidebarBounds = await sidebar.boundingBox();
  const cardBounds = await card.boundingBox();
  expect(sidebarBounds && cardBounds).toBeTruthy();
  expect(sidebarBounds!.y + sidebarBounds!.height - cardBounds!.y - cardBounds!.height).toBeLessThan(35);
  await sidebar.screenshot({ path: "docs/evidence/sidebar-pro-desktop.png" });
  await card.getByRole("button", { name: "Nâng cấp ngay" }).click();
  await expect(page).toHaveURL(/\/upgrade$/);
  await expect(page.getByRole("heading", { name: "Gói Pro phù hợp với bạn" })).toBeVisible();
});

test("short desktop: sidebar navigation scrolls independently", async ({
  page,
}) => {
  await page.setViewportSize({ width: 1280, height: 420 });
  await page.goto("/");
  const sidebar = page.locator(".sidebar");
  const logo = sidebar.getByRole("button", { name: "Hihi English — trang bài học" });
  const logoTop = (await logo.boundingBox())!.y;
  expect(await sidebar.evaluate(element => getComputedStyle(element).scrollbarWidth)).toBe("none");
  await sidebar.hover();
  await page.mouse.wheel(0, 800);
  await expect
    .poll(() => sidebar.evaluate((element) => element.scrollTop))
    .toBeGreaterThan(0);
  await expect(
    page.getByRole("button", { name: "Cá nhân", exact: true }),
  ).toBeInViewport();
  expect(Math.abs((await logo.boundingBox())!.y - logoTop)).toBeLessThan(2);
  expect(await page.evaluate(() => window.scrollY)).toBe(0);
  await page.screenshot({ path: "docs/evidence/scroll-desktop-sidebar.png" });
});

test("page and long lesson remain scrollable around practice help", async ({
  page,
}) => {
  await page.setViewportSize({ width: 1280, height: 600 });
  await page.goto("/");
  await page.locator(".hero").hover();
  await page.mouse.wheel(0, 400);
  await expect
    .poll(() => page.evaluate(() => window.scrollY))
    .toBeGreaterThan(0);
  await page.locator(".main-content").hover();
  await page.mouse.wheel(0, -2000);
  await expect.poll(() => page.evaluate(() => window.scrollY)).toBe(0);
  await page.getByRole("button", { name: "Bắt đầu hành trình" }).click();
  await page.getByRole("button", { name: "Hướng dẫn học" }).click();
  await page.keyboard.press("Escape");
  await page.getByRole("button", { name: "Đáp án", exact: true }).click();
  await page.locator(".practice-card").hover();
  await page.mouse.wheel(0, 1500);
  await expect(
    page.getByRole("button", { name: "Câu tiếp theo" }),
  ).toBeInViewport();
  await page.screenshot({ path: "docs/evidence/scroll-desktop-lesson.png" });
});

test.describe("short mobile", () => {
  test.use({
    viewport: { width: 390, height: 380 },
    isMobile: true,
    hasTouch: true,
  });

  test("bottom Pro item remains reachable on a short phone", async ({ page }) => {
    await page.goto("/");
    const navigation = page.getByRole("navigation", { name: "Điều hướng mobile" });
    await expect(navigation.getByRole("button")).toHaveCount(5);
    await expect(navigation.getByRole("button", { name: "Pro" })).toBeInViewport();
    await navigation.getByRole("button", { name: "Pro" }).click();
    await expect(page).toHaveURL(/\/upgrade$/);
    await expect(navigation.getByRole("button", { name: "Pro" })).toHaveAttribute("aria-current", "page");
  });

  test("practice help scrolls and closing it releases the page", async ({
    page,
  }) => {
    await page.goto("/");
    await page.getByRole("button", { name: "Bắt đầu hành trình" }).click();
    await expect(page.locator(".mobile-bottom-nav")).toHaveCount(0);
    await page.getByRole("button", { name: "Hướng dẫn học" }).click();
    const help = page.getByRole("dialog", { name: "Một câu, bốn bước nhỏ." });
    await help.hover();
    await page.mouse.wheel(0, 700);
    await expect
      .poll(() => help.evaluate((element) => element.scrollTop))
      .toBeGreaterThan(0);
    await expect(page.locator(".help-footnote")).toBeInViewport();
    await page.screenshot({ path: "docs/evidence/scroll-mobile-help.png" });
    await page.keyboard.press("Escape");
    await expect(help).toHaveCount(0);
    expect(
      await page
        .locator(".app-body")
        .evaluate((element) => (element as HTMLElement).inert),
    ).toBe(false);
    await page.mouse.move(190, 260);
    await page.mouse.wheel(0, 700);
    await expect
      .poll(() => page.evaluate(() => window.scrollY))
      .toBeGreaterThan(0);
  });

  test("bottom navigation adapts to breakpoints; level tabs scroll horizontally", async ({
    page,
  }) => {
    await page.goto("/");
    await page.getByRole("navigation", { name: "Điều hướng mobile" }).getByRole("button", { name: "Tiến độ" }).click();
    await expect(page.getByRole("heading", { level: 1 })).toContainText(
      "Mỗi bước đều đáng kể",
    );
    expect(
      await page
        .locator("body")
        .evaluate((element) => getComputedStyle(element).position),
    ).toBe("static");
    await page.mouse.move(190, 260);
    await page.mouse.wheel(0, 500);
    await expect
      .poll(() => page.evaluate(() => window.scrollY))
      .toBeGreaterThan(0);
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.setViewportSize({ width: 1024, height: 600 });
    await expect(page.locator(".sidebar")).toBeVisible();
    await expect(page.locator(".mobile-bottom-nav")).toHaveCount(0);
    await expect
      .poll(() =>
        page
          .locator("body")
          .evaluate((element) => getComputedStyle(element).position),
      )
      .toBe("static");
    expect(
      await page
        .locator(".app-body")
        .evaluate((element) => (element as HTMLElement).inert),
    ).toBe(false);
    await page.setViewportSize({ width: 390, height: 844 });
    await page.reload();
    await expect(page.getByRole("navigation", { name: "Điều hướng mobile" })).toBeVisible();
    const tabs = page.getByRole("tablist");
    await tabs.hover();
    await page.mouse.wheel(600, 0);
    await expect
      .poll(() => tabs.evaluate((element) => element.scrollLeft))
      .toBeGreaterThan(0);
    await expect(
      page.getByRole("tab", { name: "C2 Thành thạo" }),
    ).toBeInViewport();
    await page.screenshot({ path: "docs/evidence/scroll-mobile-levels.png" });
  });
});

test("saved sentence list scrolls to its last item", async ({ page }) => {
  await page.setViewportSize({ width: 1280, height: 600 });
  await page.addInitScript(() =>
    localStorage.setItem(
      "hihi-english-v1",
      JSON.stringify({
        saved: Array.from(
          { length: 10 },
          (_, index) => `a1-hello-${index + 1}`,
        ),
      }),
    ),
  );
  await page.goto("/");
  await page.getByRole("button", { name: "Yêu thích 10" }).click();
  await page.locator(".saved-card").first().hover();
  await page.mouse.wheel(0, 3000);
  await expect(page.locator(".saved-card").last()).toBeInViewport();
  await page.screenshot({ path: "docs/evidence/scroll-desktop-saved.png" });
});
