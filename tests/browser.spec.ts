import { test, expect } from '@playwright/test';

async function hasPaintedCelebration(page: import('@playwright/test').Page) {
  return page.locator('.celebration-confetti').evaluate(element => {
    const canvas = element as HTMLCanvasElement;
    const context = canvas.getContext('2d');
    if (!context) return false;
    const pixels = context.getImageData(0, 0, canvas.width, canvas.height).data;
    for (let index = 3; index < pixels.length; index += 4) if (pixels[index] > 0) return true;
    return false;
  });
}

test('desktop: live matching, reveal, completion, sound, drafts and saved review', async ({ page }) => {
  await page.emulateMedia({ reducedMotion: 'no-preference' });
  await page.addInitScript(() => {
    const target = window as unknown as { chimeNotes: number };
    target.chimeNotes = 0;
    const original = AudioContext.prototype.createOscillator;
    AudioContext.prototype.createOscillator = function () {
      target.chimeNotes++;
      return original.call(this);
    };
  });
  await page.goto('/');
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({ path: 'docs/evidence/desktop-final.png' });
  await page.getByRole('group', { name: 'Chủ đề cấp độ A1' }).getByRole('button', { name: /Bài học trước đây/ }).click();
  await page.locator('.topic-lesson-row').first().click();
  await expect(page.locator('.sidebar, .topbar')).toHaveCount(0);
  await expect(page.getByRole('complementary', { name: 'Nội dung cần nhớ' })).toBeVisible();
  const inputs = page.locator('.word-inputs input');
  const input = inputs.first();
  await expect(inputs).toHaveCount(4);
  await expect(page.locator('.word-tile')).toHaveCount(4);
  await expect(input).toHaveValue('');
  for (let index = 1; index < 4; index++) {
    await expect(inputs.nth(index)).toBeDisabled();
    await page.locator('.word-tile').nth(index).click();
    await expect(input).toBeFocused();
  }
  await input.fill('Mx');
  await expect(input).toBeFocused();
  await expect(inputs.nth(1)).toBeDisabled();
  await input.fill('My');
  await expect(inputs.nth(1)).toBeFocused();
  await page.keyboard.press('Space');
  await expect(inputs.nth(1)).toBeFocused();
  await expect(inputs.nth(1)).toHaveValue('');
  await inputs.nth(1).fill('nxme');
  await expect(inputs.nth(1)).toBeFocused();
  await expect(inputs.nth(2)).toBeDisabled();
  await inputs.nth(1).press('Tab');
  await expect(page.getByRole('button', { name: 'Viết lại', exact: true })).toBeFocused();
  await input.evaluate(field => {
    const data = new DataTransfer();
    data.setData('text/plain', 'My nxme is Anna.');
    field.dispatchEvent(new ClipboardEvent('paste', { clipboardData: data, bubbles: true, cancelable: true }));
  });
  await expect(page.locator('.hidden-character')).toHaveCount(1);
  await expect(page.locator('.practice-card.is-correct')).toHaveCount(0);
  await page.getByRole('button', { name: 'Đáp án', exact: true }).click();
  await expect(page.locator('.celebration-confetti')).toBeVisible();
  await expect.poll(() => hasPaintedCelebration(page)).toBe(true);
  expect(await page.locator('.celebration-confetti').evaluate(element => getComputedStyle(element).pointerEvents)).toBe('none');
  expect(await page.locator('.word-tile.is-revealed .word-answer').allTextContents()).toEqual(['My', 'name', 'is', 'Anna.']);
  await expect(page.locator('.answer-explanation')).toContainText('Vì sao viết như vậy?');
  await expect(page.locator('.answer-explanation')).toContainText('chủ ngữ số ít');
  await expect(page.locator('.answer-explanation h3, .explanation-heading')).toHaveCount(0);
  await expect.poll(() => page.evaluate(() => (window as unknown as { chimeNotes: number }).chimeNotes)).toBe(4);
  expect(await page.evaluate(() => JSON.parse(localStorage.getItem('hihi-english-v1')!).completed)).toEqual([]);
  await inputs.nth(1).fill('name');
  await expect(page.locator('.practice-card.is-correct')).toBeVisible();
  await expect(page.locator('.answer-explanation')).toHaveCount(1);
  await expect(page.locator('.celebration-confetti')).toHaveCount(1);
  await expect.poll(() => page.evaluate(() => (window as unknown as { chimeNotes: number }).chimeNotes)).toBe(8);
  await input.fill('my');
  expect(await page.evaluate(() => (window as unknown as { chimeNotes: number }).chimeNotes)).toBe(8);
  await page.getByRole('button', { name: 'Lưu', exact: true }).click();
  await expect(page.getByRole('button', { name: 'Đã lưu', exact: true })).toBeVisible();
  await page.getByRole('button', { name: 'Câu tiếp theo' }).click();
  await input.fill('I am a');
  await page.getByRole('button', { name: 'Câu trước', exact: true }).click();
  await expect(input).toHaveValue('');
  await expect(page.locator('.revealed-character')).toHaveCount(0);
  await expect(page.locator('.practice-card.is-correct')).toHaveCount(0);
  await expect(page.locator('.answer-explanation')).toHaveCount(0);
  expect(await page.evaluate(() => JSON.parse(localStorage.getItem('hihi-english-v1')!).completed)).toEqual(['a1-hello-1']);
  await input.fill('My');
  await expect(inputs.nth(1)).toBeFocused();
  await page.keyboard.type(' name is Anna.');
  await expect(inputs.nth(3)).not.toBeFocused();
  await expect(page.locator('.practice-card.is-correct')).toBeVisible();
  await expect(page.locator('.answer-explanation')).toContainText('Vì sao viết như vậy?');
  await expect.poll(() => page.evaluate(() => (window as unknown as { chimeNotes: number }).chimeNotes)).toBe(12);
  expect(await page.evaluate(() => JSON.parse(localStorage.getItem('hihi-english-v1')!).completed)).toEqual(['a1-hello-1']);
  await page.getByRole('button', { name: 'Ẩn đáp án', exact: true }).click();
  await expect(page.locator('.answer-explanation')).toHaveCount(0);
  await page.getByRole('button', { name: 'Câu tiếp theo' }).click();
  expect(await inputs.evaluateAll(fields => fields.map(field => (field as HTMLInputElement).value))).toEqual(['', '', '', '']);
  await expect(input).toBeFocused();
  await input.fill('I am a');
  await expect(inputs.nth(3)).toBeFocused();
  await page.reload();
  await expect(page.locator('.topic-lesson-row').first()).toHaveAttribute('aria-label', /Tiếp tục học/);
  await page.locator('.topic-lesson-row').first().click();
  expect(await inputs.evaluateAll(fields => fields.map(field => (field as HTMLInputElement).value))).toEqual(['I', 'am', 'a', '']);
  await expect(inputs.nth(3)).toBeFocused();
  await page.getByRole('button', { name: 'Về danh sách bài học' }).click();
  await expect(page.locator('.topic-lesson-row').first()).toBeVisible();
  await page.getByRole('button', { name: 'Yêu thích 1', exact: true }).click();
  await page.getByRole('button', { name: 'Hiện đáp án' }).click();
  await expect(page.locator('.saved-card')).toContainText('My name is Anna.');
  await page.getByRole('button', { name: 'Bắt đầu ôn' }).click();
  await expect(page.getByRole('heading', { level: 1 })).toContainText('Ôn một chút');
  await expect(input).toHaveValue('');
  await page.getByRole('button', { name: 'Về trang Đã lưu' }).click();
  await page.getByRole('button', { name: 'Bỏ lưu: Tên tôi là Anna.' }).click();
  await expect(page.getByRole('heading', { name: 'Câu hay, giữ lại đây nhé!' })).toBeVisible();
  await page.getByRole('button', { name: 'Tiến độ của tôi' }).click();
  await expect(page.locator('.celebration-confetti')).toHaveCount(0);
  await expect(page.locator('.stat-card').first().locator('strong')).toHaveText('1');
});

test('A1 JSON lessons follow level, topic, lesson and practice', async ({ page }) => {
  await page.goto('/');
  const topics = page.getByRole('group', { name: 'Chủ đề cấp độ A1' });
  expect(await topics.getByRole('button').count()).toBeGreaterThanOrEqual(8);
  await expect(page.locator('.topic-lesson-row')).toHaveCount(0);
  await expect(page.getByText('Danh sách bài học', { exact: true })).toHaveCount(0);
  await topics.getByRole('button', { name: /CHỦ ĐỀ 01/ }).click();
  await expect(page).toHaveURL(/\/lessons\/a1\/1$/);
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('Chào hỏi và giới thiệu bản thân');
  await expect(page.locator('.topic-lesson-row')).toHaveCount(15);
  await expect(page.locator('.topic-lesson-row').first()).toContainText('Chào khi gặp mặt');
  await page.reload();
  await expect(page.locator('.topic-lesson-row')).toHaveCount(15);
  await page.getByRole('button', { name: 'Tất cả chủ đề' }).click();
  await topics.getByRole('button', { name: /CHỦ ĐỀ 02/ }).click();
  await expect(page).toHaveURL(/\/lessons\/a1\/2$/);
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('Bảng chữ cái và đánh vần');
  await expect(page.locator('.topic-lesson-row').first()).toContainText('Nhận biết chữ cái');
  await page.locator('.topic-lesson-row').first().click();
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('Nhận biết chữ cái');
  await page.getByRole('button', { name: 'Về danh sách bài học' }).click();
  await expect(page).toHaveURL(/\/lessons\/a1\/2$/);
  await expect(page.locator('.topic-lesson-row').first()).toContainText('Nhận biết chữ cái');
  await page.getByRole('button', { name: 'Tất cả chủ đề' }).click();
  await page.getByRole('tab', { name: 'A2 Cơ bản' }).click();
  await expect(page.getByRole('group', { name: 'Chủ đề cấp độ A2' })).toBeVisible();
  await expect(page.locator('.topic-lesson-row')).toHaveCount(0);
});

test('topic lesson list fits a narrow phone', async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 720 });
  await page.goto('/');
  await page.getByRole('group', { name: 'Chủ đề cấp độ A1' }).getByRole('button', { name: /CHỦ ĐỀ 01/ }).click();
  await expect(page.getByRole('heading', { name: 'Chào hỏi và giới thiệu bản thân' })).toBeVisible();
  await expect(page.locator('.topic-lesson-row')).toHaveCount(15);
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
});

test('level journey keeps six selectable cards on desktop and scrolls on mobile', async ({ page }) => {
  await page.goto('/');
  const tabs = page.getByRole('tablist', { name: 'Cấp độ tiếng Anh' });
  await expect(tabs.getByRole('tab')).toHaveCount(6);
  await expect(tabs.locator('.level-emblem')).toHaveCount(6);
  await expect(tabs.getByRole('tab', { name: 'A1 Khởi đầu' })).toHaveAttribute('aria-selected', 'true');
  await tabs.screenshot({ path: 'docs/evidence/level-journey-desktop.png' });
  await tabs.getByRole('tab', { name: 'B2 Trên trung cấp' }).click();
  await expect(tabs.getByRole('tab', { name: 'B2 Trên trung cấp' })).toHaveAttribute('aria-selected', 'true');
  await page.keyboard.press('ArrowRight');
  await expect(tabs.getByRole('tab', { name: 'C1 Nâng cao' })).toHaveAttribute('aria-selected', 'true');
  await page.setViewportSize({ width: 390, height: 844 });
  await expect.poll(() => tabs.evaluate(element => element.scrollWidth > element.clientWidth)).toBe(true);
  await tabs.getByRole('tab', { name: 'C2 Thành thạo' }).click();
  await expect(tabs.getByRole('tab', { name: 'C2 Thành thạo' })).toBeInViewport();
  await tabs.screenshot({ path: 'docs/evidence/level-journey-mobile.png' });
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
});

test.describe('mobile', () => {
  test.use({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, reducedMotion: 'reduce' });

  test('header shows the logo and opens lessons', async ({ page }) => {
    await page.goto('/profile');
    const logo = page.locator('.topbar').getByRole('button', { name: 'Hihi English — trang bài học' });
    await expect(logo).toBeVisible();
    await expect(page.locator('.topbar-actions')).toBeVisible();
    await page.locator('.topbar').screenshot({ path: 'docs/evidence/mobile-header-logo.png' });
    await logo.click();
    await expect(page).toHaveURL('/');
    await page.setViewportSize({ width: 320, height: 720 });
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
    await expect(logo).toBeVisible();
  });

  test('responsive 3D surface, reduced motion, bottom navigation and long C2 sentences', async ({ page }) => {
    await page.goto('/');
    await page.evaluate(() => document.fonts.ready);
    expect(await page.locator('.floating-book').evaluate(element => getComputedStyle(element).animationName)).toBe('none');
    await expect(page.locator('.sidebar')).toHaveCount(0);
    const mobileNav = page.getByRole('navigation', { name: 'Điều hướng mobile' });
    await expect(mobileNav.getByRole('button')).toHaveCount(5);
    await expect(mobileNav.getByRole('button', { name: 'Bài học' })).toHaveAttribute('aria-current', 'page');
    await page.screenshot({ path: 'docs/evidence/mobile-final.png' });
    await page.getByRole('tab', { name: 'C2 Thành thạo' }).click();
    await page.locator('.lesson-start').nth(1).click();
    await expect(mobileNav).toHaveCount(0);
    await expect(page.getByRole('heading', { level: 1 })).toHaveText('Vượt ngoài câu chữ');
    await page.getByRole('button', { name: 'Đáp án', exact: true }).click();
    await expect(page.locator('.celebration-confetti')).toBeVisible();
    await expect(page.locator('.celebration-confetti')).toHaveAttribute('data-motion', 'reduced');
    await expect.poll(() => hasPaintedCelebration(page)).toBe(true);
    await expect(page.locator('.answer-explanation')).toContainText('Vì sao viết như vậy?');
    await expect(page.locator('.answer-explanation')).toContainText('nhượng bộ');
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
    const heights = await page.locator('.practice-actions button,.sentence-navigation button').evaluateAll(buttons => buttons.map(button => button.getBoundingClientRect().height));
    expect(heights.every(height => height >= 44)).toBe(true);
    await page.screenshot({ path: 'docs/evidence/mobile-practice-final.png', fullPage: true });
  });
});
