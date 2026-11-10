# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: browser.spec.ts >> A1 JSON lessons follow level, topic, lesson and practice
- Location: tests\browser.spec.ts:125:1

# Error details

```
Error: expect(received).toBeGreaterThanOrEqual(expected)

Expected: >= 8
Received:    0
```

# Page snapshot

```yaml
- generic [active]:
  - button "Open Next.js Dev Tools" [ref=e6] [cursor=pointer]
  - alert [ref=e10]
```

# Test source

```ts
  28  |   await page.getByRole('group', { name: 'Chủ đề cấp độ A1' }).getByRole('button', { name: /Bài học trước đây/ }).click();
  29  |   await page.locator('.topic-lesson-row').first().click();
  30  |   await expect(page.locator('.sidebar, .topbar')).toHaveCount(0);
  31  |   await expect(page.getByRole('complementary', { name: 'Nội dung cần nhớ' })).toBeVisible();
  32  |   const inputs = page.locator('.word-inputs input');
  33  |   const input = inputs.first();
  34  |   await expect(inputs).toHaveCount(4);
  35  |   await expect(page.locator('.word-tile')).toHaveCount(4);
  36  |   await expect(input).toHaveValue('');
  37  |   for (let index = 1; index < 4; index++) {
  38  |     await expect(inputs.nth(index)).toBeDisabled();
  39  |     await page.locator('.word-tile').nth(index).click();
  40  |     await expect(input).toBeFocused();
  41  |   }
  42  |   await input.fill('Mx');
  43  |   await expect(input).toBeFocused();
  44  |   await expect(inputs.nth(1)).toBeDisabled();
  45  |   await input.fill('My');
  46  |   await expect(inputs.nth(1)).toBeFocused();
  47  |   await page.keyboard.press('Space');
  48  |   await expect(inputs.nth(1)).toBeFocused();
  49  |   await expect(inputs.nth(1)).toHaveValue('');
  50  |   await inputs.nth(1).fill('nxme');
  51  |   await expect(inputs.nth(1)).toBeFocused();
  52  |   await expect(inputs.nth(2)).toBeDisabled();
  53  |   await inputs.nth(1).press('Tab');
  54  |   await expect(page.getByRole('button', { name: 'Viết lại', exact: true })).toBeFocused();
  55  |   await input.evaluate(field => {
  56  |     const data = new DataTransfer();
  57  |     data.setData('text/plain', 'My nxme is Anna.');
  58  |     field.dispatchEvent(new ClipboardEvent('paste', { clipboardData: data, bubbles: true, cancelable: true }));
  59  |   });
  60  |   await expect(page.locator('.hidden-character')).toHaveCount(1);
  61  |   await expect(page.locator('.practice-card.is-correct')).toHaveCount(0);
  62  |   await page.getByRole('button', { name: 'Đáp án', exact: true }).click();
  63  |   await expect(page.locator('.celebration-confetti')).toBeVisible();
  64  |   await expect.poll(() => hasPaintedCelebration(page)).toBe(true);
  65  |   expect(await page.locator('.celebration-confetti').evaluate(element => getComputedStyle(element).pointerEvents)).toBe('none');
  66  |   expect(await page.locator('.word-tile.is-revealed .word-answer').allTextContents()).toEqual(['My', 'name', 'is', 'Anna.']);
  67  |   await expect(page.locator('.answer-explanation')).toContainText('Vì sao viết như vậy?');
  68  |   await expect(page.locator('.answer-explanation')).toContainText('chủ ngữ số ít');
  69  |   await expect(page.locator('.answer-explanation h3, .explanation-heading')).toHaveCount(0);
  70  |   await expect.poll(() => page.evaluate(() => (window as unknown as { chimeNotes: number }).chimeNotes)).toBe(4);
  71  |   expect(await page.evaluate(() => JSON.parse(localStorage.getItem('hihi-english-v1')!).completed)).toEqual([]);
  72  |   await inputs.nth(1).fill('name');
  73  |   await expect(page.locator('.practice-card.is-correct')).toBeVisible();
  74  |   await expect(page.locator('.answer-explanation')).toHaveCount(1);
  75  |   await expect(page.locator('.celebration-confetti')).toHaveCount(1);
  76  |   await expect.poll(() => page.evaluate(() => (window as unknown as { chimeNotes: number }).chimeNotes)).toBe(8);
  77  |   await input.fill('my');
  78  |   expect(await page.evaluate(() => (window as unknown as { chimeNotes: number }).chimeNotes)).toBe(8);
  79  |   await page.getByRole('button', { name: 'Lưu', exact: true }).click();
  80  |   await expect(page.getByRole('button', { name: 'Đã lưu', exact: true })).toBeVisible();
  81  |   await page.getByRole('button', { name: 'Câu tiếp theo' }).click();
  82  |   await input.fill('I am a');
  83  |   await page.getByRole('button', { name: 'Câu trước', exact: true }).click();
  84  |   await expect(input).toHaveValue('');
  85  |   await expect(page.locator('.revealed-character')).toHaveCount(0);
  86  |   await expect(page.locator('.practice-card.is-correct')).toHaveCount(0);
  87  |   await expect(page.locator('.answer-explanation')).toHaveCount(0);
  88  |   expect(await page.evaluate(() => JSON.parse(localStorage.getItem('hihi-english-v1')!).completed)).toEqual(['a1-hello-1']);
  89  |   await input.fill('My');
  90  |   await expect(inputs.nth(1)).toBeFocused();
  91  |   await page.keyboard.type(' name is Anna.');
  92  |   await expect(inputs.nth(3)).not.toBeFocused();
  93  |   await expect(page.locator('.practice-card.is-correct')).toBeVisible();
  94  |   await expect(page.locator('.answer-explanation')).toContainText('Vì sao viết như vậy?');
  95  |   await expect.poll(() => page.evaluate(() => (window as unknown as { chimeNotes: number }).chimeNotes)).toBe(12);
  96  |   expect(await page.evaluate(() => JSON.parse(localStorage.getItem('hihi-english-v1')!).completed)).toEqual(['a1-hello-1']);
  97  |   await page.getByRole('button', { name: 'Ẩn đáp án', exact: true }).click();
  98  |   await expect(page.locator('.answer-explanation')).toHaveCount(0);
  99  |   await page.getByRole('button', { name: 'Câu tiếp theo' }).click();
  100 |   expect(await inputs.evaluateAll(fields => fields.map(field => (field as HTMLInputElement).value))).toEqual(['', '', '', '']);
  101 |   await expect(input).toBeFocused();
  102 |   await input.fill('I am a');
  103 |   await expect(inputs.nth(3)).toBeFocused();
  104 |   await page.reload();
  105 |   await expect(page.locator('.topic-lesson-row').first()).toHaveAttribute('aria-label', /Tiếp tục học/);
  106 |   await page.locator('.topic-lesson-row').first().click();
  107 |   expect(await inputs.evaluateAll(fields => fields.map(field => (field as HTMLInputElement).value))).toEqual(['I', 'am', 'a', '']);
  108 |   await expect(inputs.nth(3)).toBeFocused();
  109 |   await page.getByRole('button', { name: 'Về danh sách bài học' }).click();
  110 |   await expect(page.locator('.topic-lesson-row').first()).toBeVisible();
  111 |   await page.getByRole('button', { name: 'Yêu thích 1', exact: true }).click();
  112 |   await page.getByRole('button', { name: 'Hiện đáp án' }).click();
  113 |   await expect(page.locator('.saved-card')).toContainText('My name is Anna.');
  114 |   await page.getByRole('button', { name: 'Bắt đầu ôn' }).click();
  115 |   await expect(page.getByRole('heading', { level: 1 })).toContainText('Ôn một chút');
  116 |   await expect(input).toHaveValue('');
  117 |   await page.getByRole('button', { name: 'Về trang Đã lưu' }).click();
  118 |   await page.getByRole('button', { name: 'Bỏ lưu: Tên tôi là Anna.' }).click();
  119 |   await expect(page.getByRole('heading', { name: 'Câu hay, giữ lại đây nhé!' })).toBeVisible();
  120 |   await page.getByRole('button', { name: 'Tiến độ của tôi' }).click();
  121 |   await expect(page.locator('.celebration-confetti')).toHaveCount(0);
  122 |   await expect(page.locator('.stat-card').first().locator('strong')).toHaveText('1');
  123 | });
  124 | 
  125 | test('A1 JSON lessons follow level, topic, lesson and practice', async ({ page }) => {
  126 |   await page.goto('/');
  127 |   const topics = page.getByRole('group', { name: 'Chủ đề cấp độ A1' });
> 128 |   expect(await topics.getByRole('button').count()).toBeGreaterThanOrEqual(8);
      |                                                    ^ Error: expect(received).toBeGreaterThanOrEqual(expected)
  129 |   await expect(page.locator('.topic-lesson-row')).toHaveCount(0);
  130 |   await expect(page.getByText('Danh sách bài học', { exact: true })).toHaveCount(0);
  131 |   await topics.getByRole('button', { name: /CHỦ ĐỀ 01/ }).click();
  132 |   await expect(page).toHaveURL(/\/lessons\/a1\/1$/);
  133 |   await expect(page.getByRole('heading', { level: 1 })).toHaveText('Chào hỏi và giới thiệu bản thân');
  134 |   await expect(page.locator('.topic-lesson-row')).toHaveCount(15);
  135 |   await expect(page.locator('.topic-lesson-row').first()).toContainText('Chào khi gặp mặt');
  136 |   await page.reload();
  137 |   await expect(page.locator('.topic-lesson-row')).toHaveCount(15);
  138 |   await page.getByRole('button', { name: 'Tất cả chủ đề' }).click();
  139 |   await topics.getByRole('button', { name: /CHỦ ĐỀ 02/ }).click();
  140 |   await expect(page).toHaveURL(/\/lessons\/a1\/2$/);
  141 |   await expect(page.getByRole('heading', { level: 1 })).toHaveText('Bảng chữ cái và đánh vần');
  142 |   await expect(page.locator('.topic-lesson-row').first()).toContainText('Nhận biết chữ cái');
  143 |   await page.locator('.topic-lesson-row').first().click();
  144 |   await expect(page.getByRole('heading', { level: 1 })).toHaveText('Nhận biết chữ cái');
  145 |   await page.getByRole('button', { name: 'Về danh sách bài học' }).click();
  146 |   await expect(page).toHaveURL(/\/lessons\/a1\/2$/);
  147 |   await expect(page.locator('.topic-lesson-row').first()).toContainText('Nhận biết chữ cái');
  148 |   await page.getByRole('button', { name: 'Tất cả chủ đề' }).click();
  149 |   await page.getByRole('tab', { name: 'A2 Cơ bản' }).click();
  150 |   await expect(page.getByRole('group', { name: 'Chủ đề cấp độ A2' })).toBeVisible();
  151 |   await expect(page.locator('.topic-lesson-row')).toHaveCount(0);
  152 | });
  153 | 
  154 | test('topic lesson list fits a narrow phone', async ({ page }) => {
  155 |   await page.setViewportSize({ width: 320, height: 720 });
  156 |   await page.goto('/');
  157 |   await page.getByRole('group', { name: 'Chủ đề cấp độ A1' }).getByRole('button', { name: /CHỦ ĐỀ 01/ }).click();
  158 |   await expect(page.getByRole('heading', { name: 'Chào hỏi và giới thiệu bản thân' })).toBeVisible();
  159 |   await expect(page.locator('.topic-lesson-row')).toHaveCount(15);
  160 |   expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
  161 | });
  162 | 
  163 | test('level journey keeps six selectable cards on desktop and scrolls on mobile', async ({ page }) => {
  164 |   await page.goto('/');
  165 |   const tabs = page.getByRole('tablist', { name: 'Cấp độ tiếng Anh' });
  166 |   await expect(tabs.getByRole('tab')).toHaveCount(6);
  167 |   await expect(tabs.locator('.level-emblem')).toHaveCount(6);
  168 |   await expect(tabs.getByRole('tab', { name: 'A1 Khởi đầu' })).toHaveAttribute('aria-selected', 'true');
  169 |   await tabs.screenshot({ path: 'docs/evidence/level-journey-desktop.png' });
  170 |   await tabs.getByRole('tab', { name: 'B2 Trên trung cấp' }).click();
  171 |   await expect(tabs.getByRole('tab', { name: 'B2 Trên trung cấp' })).toHaveAttribute('aria-selected', 'true');
  172 |   await page.keyboard.press('ArrowRight');
  173 |   await expect(tabs.getByRole('tab', { name: 'C1 Nâng cao' })).toHaveAttribute('aria-selected', 'true');
  174 |   await page.setViewportSize({ width: 390, height: 844 });
  175 |   await expect.poll(() => tabs.evaluate(element => element.scrollWidth > element.clientWidth)).toBe(true);
  176 |   await tabs.getByRole('tab', { name: 'C2 Thành thạo' }).click();
  177 |   await expect(tabs.getByRole('tab', { name: 'C2 Thành thạo' })).toBeInViewport();
  178 |   await tabs.screenshot({ path: 'docs/evidence/level-journey-mobile.png' });
  179 |   expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
  180 | });
  181 | 
  182 | test.describe('mobile', () => {
  183 |   test.use({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, reducedMotion: 'reduce' });
  184 | 
  185 |   test('header shows the logo and opens lessons', async ({ page }) => {
  186 |     await page.goto('/profile');
  187 |     const logo = page.locator('.topbar').getByRole('button', { name: 'Hihi English — trang bài học' });
  188 |     await expect(logo).toBeVisible();
  189 |     await expect(page.locator('.topbar-actions')).toBeVisible();
  190 |     await page.locator('.topbar').screenshot({ path: 'docs/evidence/mobile-header-logo.png' });
  191 |     await logo.click();
  192 |     await expect(page).toHaveURL('/');
  193 |     await page.setViewportSize({ width: 320, height: 720 });
  194 |     expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
  195 |     await expect(logo).toBeVisible();
  196 |   });
  197 | 
  198 |   test('responsive 3D surface, reduced motion, bottom navigation and long C2 sentences', async ({ page }) => {
  199 |     await page.goto('/');
  200 |     await page.evaluate(() => document.fonts.ready);
  201 |     expect(await page.locator('.floating-book').evaluate(element => getComputedStyle(element).animationName)).toBe('none');
  202 |     await expect(page.locator('.sidebar')).toHaveCount(0);
  203 |     const mobileNav = page.getByRole('navigation', { name: 'Điều hướng mobile' });
  204 |     await expect(mobileNav.getByRole('button')).toHaveCount(5);
  205 |     await expect(mobileNav.getByRole('button', { name: 'Bài học' })).toHaveAttribute('aria-current', 'page');
  206 |     await page.screenshot({ path: 'docs/evidence/mobile-final.png' });
  207 |     await page.getByRole('tab', { name: 'C2 Thành thạo' }).click();
  208 |     await page.locator('.lesson-start').nth(1).click();
  209 |     await expect(mobileNav).toHaveCount(0);
  210 |     await expect(page.getByRole('heading', { level: 1 })).toHaveText('Vượt ngoài câu chữ');
  211 |     await page.getByRole('button', { name: 'Đáp án', exact: true }).click();
  212 |     await expect(page.locator('.celebration-confetti')).toBeVisible();
  213 |     await expect(page.locator('.celebration-confetti')).toHaveAttribute('data-motion', 'reduced');
  214 |     await expect.poll(() => hasPaintedCelebration(page)).toBe(true);
  215 |     await expect(page.locator('.answer-explanation')).toContainText('Vì sao viết như vậy?');
  216 |     await expect(page.locator('.answer-explanation')).toContainText('nhượng bộ');
  217 |     expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBe(true);
  218 |     const heights = await page.locator('.practice-actions button,.sentence-navigation button').evaluateAll(buttons => buttons.map(button => button.getBoundingClientRect().height));
  219 |     expect(heights.every(height => height >= 44)).toBe(true);
  220 |     await page.screenshot({ path: 'docs/evidence/mobile-practice-final.png', fullPage: true });
  221 |   });
  222 | });
  223 | 
```