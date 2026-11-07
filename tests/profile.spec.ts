import { test, expect } from "@playwright/test";

const study = { saved: ["a1-hello-1"], completed: ["a1-hello-1"], drafts: {}, positions: { "a1-hello": 3 }, days: [], sound: true, lastLesson: "a1-hello" };
const user = { id: "account-a", email: "learner@example.com", name: "Bạn Học", hasPassword: true, study };
const avatarPng = Buffer.from("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+/lN8AAAAASUVORK5CYII=", "base64");

test("guest sees local progress and can continue at the saved position", async ({ page }) => {
  await page.addInitScript(state => localStorage.setItem("hihi-english-v1", JSON.stringify(state)), study);
  await page.route("**/api/app/me", route => route.fulfill({ json: { user: null } }));
  await page.goto("/profile");
  await expect(page).toHaveURL(/\/profile$/);
  await expect(page.locator(".profile-identity")).toBeVisible();
  await expect(page.getByText("Cá nhân.", { exact: true })).toHaveCount(0);
  await expect(page.getByText("Tiến độ học", { exact: true })).toHaveCount(0);
  await expect(page.locator(".profile-stats")).toContainText("1");
  await page.getByRole("button", { name: "Học tiếp" }).click();
  await expect(page.getByRole("progressbar", { name: "Tiến trình câu hỏi" })).toHaveAttribute("aria-valuetext", "Câu 4 trên 10");
});

test("guest profile menu opens login on desktop and mobile", async ({ page }) => {
  await page.route("**/api/app/me", route => route.fulfill({ json: { user: null } }));
  for (const width of [1440, 390]) {
    await page.setViewportSize({ width, height: 844 });
    await page.goto("/");
    const navigation = width === 390 ? page.getByRole("navigation", { name: "Điều hướng mobile" }) : page.locator(".main-nav");
    await navigation.getByRole("button", { name: "Cá nhân" }).click();
    await expect(page.getByRole("dialog", { name: "Chào mừng bạn trở lại" })).toBeVisible();
    await expect(page).toHaveURL(/\/$/);
  }
});

test("new guest sees start invitation and empty saved state", async ({ page }) => {
  await page.route("**/api/app/me", route => route.fulfill({ json: { user: null } }));
  await page.goto("/profile");
  await expect(page.getByRole("heading", { name: "Bắt đầu từ bài học đầu tiên" })).toBeVisible();
  await expect(page.getByRole("button", { name: /Luyện lại câu đã lưu/ })).toBeDisabled();
  await page.getByRole("button", { name: /Câu đã lưu/ }).first().click();
  await expect(page.getByRole("heading", { name: "Câu đã lưu." })).toBeVisible();
});

test("signed-in learner edits name, changes password, and follows shortcuts", async ({ page }) => {
  await page.route("**/api/app/me", route => route.fulfill({ json: { user } }));
  await page.route("**/api/app/progress", route => route.fulfill({ json: { ok: true } }));
  await page.route("**/api/app/profile", async route => {
    const payload = route.request().postDataJSON();
    await route.fulfill({ json: { user: { ...user, name: payload.name } } });
  });
  await page.route("**/api/app/change-password", route => route.fulfill({ json: { ok: true } }));
  await page.goto("/profile");
  await expect(page.getByText("learner@example.com")).toBeVisible();
  await page.locator(".profile-identity").screenshot({ path: "docs/evidence/profile-identity-desktop.png" });
  await page.getByRole("button", { name: "Sửa tên" }).click();
  await page.getByLabel("Tên hiển thị").fill("Tên Mới");
  await page.getByRole("button", { name: "Lưu tên" }).click();
  await expect(page.locator(".profile-identity-copy h2")).toHaveText("Tên Mới");
  await expect(page.getByRole("status").filter({ hasText: "Đã cập nhật tên" })).toBeVisible();
  await page.getByRole("button", { name: "Đổi mật khẩu" }).click();
  const passwordDialog = page.getByRole("dialog", { name: "Đổi mật khẩu" });
  await expect(passwordDialog).toBeVisible();
  await passwordDialog.getByLabel("Mật khẩu hiện tại", { exact: true }).fill("old-password");
  await passwordDialog.getByLabel("Mật khẩu mới", { exact: true }).fill("new-password-123");
  await passwordDialog.getByLabel("Xác nhận mật khẩu mới", { exact: true }).fill("new-password-123");
  await passwordDialog.getByRole("button", { name: "Đổi mật khẩu", exact: true }).click();
  await expect(passwordDialog).toHaveCount(0);
  await expect(page.getByRole("status").filter({ hasText: "Đã đổi mật khẩu" })).toBeVisible();
  await page.getByRole("button", { name: "Xem tiến độ" }).click();
  await expect(page.getByRole("heading", { name: "Mỗi bước đều đáng kể." })).toBeVisible();
  await page.getByRole("button", { name: "Cá nhân", exact: true }).first().click();
  await page.getByRole("button", { name: /Luyện lại câu đã lưu/ }).click();
  await expect(page.locator(".study-topbar")).toBeVisible();
});

test("password dialog supports visibility, API errors, Escape and mobile width", async ({ page }) => {
  await page.setViewportSize({ width: 375, height: 812 });
  await page.route("**/api/app/me", route => route.fulfill({ json: { user } }));
  await page.route("**/api/app/progress", route => route.fulfill({ json: { ok: true } }));
  await page.route("**/api/app/change-password", route => route.fulfill({ status: 401, json: { error: "Mật khẩu hiện tại không đúng." } }));
  await page.goto("/profile");
  await page.getByRole("button", { name: "Đổi mật khẩu" }).click();
  const dialog = page.getByRole("dialog", { name: "Đổi mật khẩu" });
  await expect(dialog).toBeVisible();
  await page.screenshot({ path: "docs/evidence/profile-change-password-mobile.png" });
  await dialog.getByLabel("Mật khẩu hiện tại", { exact: true }).fill("wrong-password");
  await dialog.getByLabel("Mật khẩu mới", { exact: true }).fill("new-password-123");
  await dialog.getByLabel("Xác nhận mật khẩu mới", { exact: true }).fill("new-password-123");
  await dialog.getByRole("button", { name: "Hiện mật khẩu mới", exact: true }).click();
  await expect(dialog.getByLabel("Mật khẩu mới", { exact: true })).toHaveAttribute("type", "text");
  await dialog.getByRole("button", { name: "Đổi mật khẩu", exact: true }).click();
  await expect(dialog.getByRole("alert")).toContainText("Mật khẩu hiện tại không đúng");
  expect(await dialog.evaluate(element => element.scrollWidth <= element.clientWidth)).toBeTruthy();
  await page.keyboard.press("Escape");
  await expect(dialog).toHaveCount(0);
});

test("new account starts with empty progress and hides password change for Google only", async ({ page }) => {
  await page.route("**/api/app/me", route => route.fulfill({ json: { user: { ...user, hasPassword: false, study: null } } }));
  await page.route("**/api/app/progress", route => route.fulfill({ json: { ok: true } }));
  await page.goto("/profile");
  await expect(page.getByRole("heading", { name: "Bắt đầu từ bài học đầu tiên" })).toBeVisible();
  await expect(page.getByRole("button", { name: /Luyện lại câu đã lưu/ })).toBeDisabled();
  await expect(page.getByRole("button", { name: "Đổi mật khẩu" })).toHaveCount(0);
  await expect(page.locator(".profile-stats")).toContainText("0");
});

test("failed sync and offline profile save keep the profile usable", async ({ page }) => {
  await page.route("**/api/app/me", route => route.fulfill({ json: { user } }));
  await page.route("**/api/app/progress", route => route.fulfill({ status: 503, json: { error: "offline" } }));
  await page.route("**/api/app/profile", route => route.abort());
  await page.goto("/profile");
  await expect(page.getByText("Chưa đồng bộ được tiến độ.", { exact: false })).toBeVisible();
  await expect(page.getByText("Tiến độ học", { exact: true })).toHaveCount(0);
  await page.getByRole("button", { name: "Sửa tên" }).click();
  await page.getByLabel("Tên hiển thị").fill("Tên khi offline");
  await page.getByRole("button", { name: "Lưu tên" }).click();
  await expect(page.locator(".profile-feedback[role='alert']")).toContainText("Không thể kết nối máy chủ");
  await expect(page.locator(".profile-identity-copy h2")).toHaveText("Bạn Học");
});

test("profile is usable on a narrow phone", async ({ page }) => {
  await page.setViewportSize({ width: 375, height: 812 });
  await page.route("**/api/app/me", route => route.fulfill({ json: { user: null } }));
  await page.goto("/profile");
  const navigation = page.getByRole("navigation", { name: "Điều hướng mobile" });
  await expect(navigation.getByRole("button", { name: "Cá nhân" })).toHaveAttribute("aria-current", "page");
  await expect(page.locator(".profile-identity")).toBeVisible();
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBeTruthy();
});

test("profile avatar uploads and appears again after reload on mobile", async ({ page }) => {
  await page.setViewportSize({ width: 375, height: 812 });
  let avatarUrl: string | null = null;
  await page.route("**/api/app/me", route => route.fulfill({ json: { user: { ...user, avatarUrl } } }));
  await page.route("**/api/app/progress", route => route.fulfill({ json: { ok: true } }));
  await page.route("**/api/app/avatar", route => {
    avatarUrl = "https://res.cloudinary.com/demo/image/upload/avatar.png";
    return route.fulfill({ json: { avatarUrl } });
  });
  await page.goto("/profile");
  await expect(page.locator(".profile-avatar")).toContainText("BH");
  await page.locator(".profile-identity").screenshot({ path: "docs/evidence/profile-identity-mobile.png" });
  await page.getByRole("button", { name: "Thay ảnh đại diện" }).focus();
  await expect(page.getByRole("button", { name: "Thay ảnh đại diện" })).toBeFocused();
  await page.getByLabel("Chọn ảnh đại diện").setInputFiles({ name: "avatar.png", mimeType: "image/png", buffer: avatarPng });
  await expect(page.getByRole("status").filter({ hasText: "Đã cập nhật ảnh đại diện" })).toBeVisible();
  await expect(page.locator(".profile-avatar img")).toHaveAttribute("src", avatarUrl);
  await expect(page.locator("button.avatar img")).toHaveAttribute("src", avatarUrl);
  await page.reload();
  await expect(page.locator(".profile-avatar img")).toHaveAttribute("src", avatarUrl);
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth)).toBeTruthy();
});

test("profile keeps current avatar when upload fails", async ({ page }) => {
  const previousUrl = "https://res.cloudinary.com/demo/image/upload/previous.png";
  await page.route("**/api/app/me", route => route.fulfill({ json: { user: { ...user, avatarUrl: previousUrl } } }));
  await page.route("**/api/app/progress", route => route.fulfill({ json: { ok: true } }));
  await page.route("**/api/app/avatar", route => route.fulfill({ status: 503, json: { error: "Chức năng tải ảnh chưa được cấu hình." } }));
  await page.goto("/profile");
  await page.getByLabel("Chọn ảnh đại diện").setInputFiles({ name: "avatar.png", mimeType: "image/png", buffer: avatarPng });
  await expect(page.locator(".profile-feedback[role='alert']")).toContainText("Chức năng tải ảnh chưa được cấu hình");
  await expect(page.locator(".profile-avatar img")).toHaveAttribute("src", previousUrl);
});
