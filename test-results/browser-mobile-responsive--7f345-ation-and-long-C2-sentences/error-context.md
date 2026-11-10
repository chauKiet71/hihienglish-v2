# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: browser.spec.ts >> mobile >> responsive 3D surface, reduced motion, bottom navigation and long C2 sentences
- Location: tests\browser.spec.ts:198:3

# Error details

```
Test timeout of 30000ms exceeded.
```

```
Error: locator.evaluate: Test timeout of 30000ms exceeded.
Call log:
  - waiting for locator('.floating-book')

```

# Page snapshot

```yaml
- generic [active] [ref=e1]:
  - button "Open Next.js Dev Tools" [ref=e7] [cursor=pointer]
  - alert [ref=e11]
  - generic [ref=e12]:
    - link "Đến nội dung chính" [ref=e13] [cursor=pointer]:
      - /url: "#main-content"
    - generic [ref=e14]:
      - banner [ref=e15]:
        - button "Hihi English — trang bài học" [ref=e17] [cursor=pointer]:
          - generic [aria-hidden] [ref=e19]:
            - text: hihi
            - generic [ref=e20]: english
            - generic [ref=e21]: .
        - generic [ref=e22]:
          - generic "Số ngày học liên tiếp" [ref=e23]: "0"
          - button "Tắt âm thanh chúc mừng" [pressed] [ref=e27] [cursor=pointer]
          - button "Đăng nhập" [ref=e32] [cursor=pointer]
      - main [ref=e33]:
        - generic [ref=e34]:
          - region "Bắt đầu học" [ref=e35]:
            - generic [ref=e36]:
              - generic [ref=e37]: Nhỏ mỗi ngày, lớn tương lai
              - heading "Mở một bài học. Mở thêm một khả năng." [level=2] [ref=e42]:
                - generic [ref=e43]:
                  - generic [ref=e44]: Mở
                  - generic [ref=e45]: một
                  - generic [ref=e46]: bài
                  - generic [ref=e47]: học.
                - generic [ref=e48]:
                  - generic [ref=e49]: Mở
                  - generic [ref=e50]: thêm
                  - generic [ref=e51]: một
                  - generic [ref=e52]: khả năng.
              - paragraph [ref=e54]: Từ “Hello” đầu tiên đến những ý tưởng lớn. Dịch từng câu, gõ từng từ, thấy mình tiến bộ mỗi ngày.
              - button [ref=e55] [cursor=pointer]
              - generic [ref=e59]:
                - generic [ref=e61]: 0%
                - generic [ref=e62]:
                  - generic [ref=e63]: Bắt đầu · A1 · Chủ đề 01
                  - strong [ref=e64]: Bài 1 · Chào khi gặp mặt
                  - emphasis [ref=e65]: 0/20 câu đã hoàn thành
            - generic [aria-hidden]:
              - generic:
                - generic:
                  - generic:
                    - generic:
                      - generic:
                        - generic: A1 · Chủ đề 01
                        - generic: Dịch sang tiếng Anh
                        - generic: Tôi là một học sinh.
                        - generic:
                          - generic: I
                          - generic: am
                          - generic: a
                          - generic: student.
                        - generic:
                          - generic: Câu 9/20
                          - generic: 45%
              - generic: +10 XP
              - generic: A
              - generic: 文A
              - generic: Hi
              - generic:
                - generic:
                  - generic:
                    - generic:
                      - text: Hello
                      - generic: "!"
          - region [ref=e66]:
            - generic [ref=e68]:
              - heading "Lộ trình của bạn" [level=2] [ref=e69]
              - paragraph [ref=e70]: Sáu cấp độ từ người mới bắt đầu đến thành thạo. Chọn một cấp để xem chủ đề.
            - tablist "Cấp độ tiếng Anh" [ref=e72]:
              - tab "A1 Khởi đầu" [selected] [ref=e73] [cursor=pointer]:
                - generic [aria-hidden] [ref=e74]: Bạn đang ở đây
                - generic [ref=e76]: A1
                - strong [aria-hidden] [ref=e80]: A1
                - generic [aria-hidden] [ref=e81]: Khởi đầu
                - generic [aria-hidden] [ref=e83]: 0% · 300 bài
              - tab "A2 Cơ bản" [ref=e84] [cursor=pointer]:
                - generic [ref=e86]: A2
                - strong [aria-hidden] [ref=e90]: A2
                - generic [aria-hidden] [ref=e91]: Cơ bản
                - generic [aria-hidden] [ref=e93]: 0% · 137 bài
              - tab "B1 Trung cấp" [ref=e94] [cursor=pointer]:
                - generic [ref=e96]: B1
                - strong [aria-hidden] [ref=e100]: B1
                - generic [aria-hidden] [ref=e101]: Trung cấp
                - generic [aria-hidden] [ref=e103]: 0% · 180 bài
              - tab "B2 Trên trung cấp" [ref=e104] [cursor=pointer]:
                - generic [ref=e106]: B2
                - strong [aria-hidden] [ref=e110]: B2
                - generic [aria-hidden] [ref=e111]: Trên trung cấp
                - generic [aria-hidden] [ref=e113]: 0% · 300 bài
              - tab "C1 Nâng cao" [ref=e114] [cursor=pointer]:
                - generic [ref=e116]: C1
                - strong [aria-hidden] [ref=e120]: C1
                - generic [aria-hidden] [ref=e121]: Nâng cao
                - generic [aria-hidden] [ref=e123]: 0% · 60 bài
              - tab "C2 Thành thạo" [ref=e124] [cursor=pointer]:
                - generic [ref=e126]: C2
                - strong [aria-hidden] [ref=e130]: C2
                - generic [aria-hidden] [ref=e131]: Thành thạo
                - generic [aria-hidden] [ref=e133]: 0% · 60 bài
            - tabpanel "A1 Khởi đầu" [ref=e134]:
              - generic [ref=e135]:
                - heading "Chủ đề cấp độ A1" [level=3] [ref=e136]
                - group "Chủ đề cấp độ A1" [ref=e137]:
                  - button "CHỦ ĐỀ 01 Chào hỏi và giới thiệu bản thân 15 bài 0%" [ref=e138] [cursor=pointer]:
                    - generic [ref=e142]: CHỦ ĐỀ 01
                    - strong [ref=e143]: Chào hỏi và giới thiệu bản thân
                    - generic [ref=e144]:
                      - generic [ref=e145]: 15 bài
                      - generic [ref=e147]: 0%
                  - button "CHỦ ĐỀ 02 Bảng chữ cái và đánh vần 15 bài 0%" [ref=e148] [cursor=pointer]:
                    - generic [ref=e150]: Aa
                    - generic [ref=e151]: CHỦ ĐỀ 02
                    - strong [ref=e152]: Bảng chữ cái và đánh vần
                    - generic [ref=e153]:
                      - generic [ref=e154]: 15 bài
                      - generic [ref=e156]: 0%
                  - button "CHỦ ĐỀ 03 Số đếm, ngày và giờ 15 bài 0%" [ref=e157] [cursor=pointer]:
                    - generic [ref=e162]: CHỦ ĐỀ 03
                    - strong [ref=e163]: Số đếm, ngày và giờ
                    - generic [ref=e164]:
                      - generic [ref=e165]: 15 bài
                      - generic [ref=e167]: 0%
                  - button "CHỦ ĐỀ 04 Gia đình 15 bài 0%" [ref=e168] [cursor=pointer]:
                    - generic [ref=e175]: CHỦ ĐỀ 04
                    - strong [ref=e176]: Gia đình
                    - generic [ref=e177]:
                      - generic [ref=e178]: 15 bài
                      - generic [ref=e180]: 0%
                  - button "CHỦ ĐỀ 05 Bạn bè 15 bài 0%" [ref=e181] [cursor=pointer]:
                    - generic [ref=e186]: CHỦ ĐỀ 05
                    - strong [ref=e187]: Bạn bè
                    - generic [ref=e188]:
                      - generic [ref=e189]: 15 bài
                      - generic [ref=e191]: 0%
                  - button "CHỦ ĐỀ 06 Đồ vật trong lớp học 15 bài 0%" [ref=e192] [cursor=pointer]:
                    - generic [ref=e197]: CHỦ ĐỀ 06
                    - strong [ref=e198]: Đồ vật trong lớp học
                    - generic [ref=e199]:
                      - generic [ref=e200]: 15 bài
                      - generic [ref=e202]: 0%
                  - button "CHỦ ĐỀ 07 Màu sắc và hình dạng 15 bài 0%" [ref=e203] [cursor=pointer]:
                    - generic [ref=e209]: CHỦ ĐỀ 07
                    - strong [ref=e210]: Màu sắc và hình dạng
                    - generic [ref=e211]:
                      - generic [ref=e212]: 15 bài
                      - generic [ref=e214]: 0%
                  - button "CHỦ ĐỀ 08 Cơ thể người 15 bài 0%" [ref=e215] [cursor=pointer]:
                    - generic [ref=e219]: CHỦ ĐỀ 08
                    - strong [ref=e220]: Cơ thể người
                    - generic [ref=e221]:
                      - generic [ref=e222]: 15 bài
                      - generic [ref=e224]: 0%
                  - button "CHỦ ĐỀ 09 Quần áo 15 bài 0%" [ref=e225] [cursor=pointer]:
                    - generic [ref=e229]: CHỦ ĐỀ 09
                    - strong [ref=e230]: Quần áo
                    - generic [ref=e231]:
                      - generic [ref=e232]: 15 bài
                      - generic [ref=e234]: 0%
                  - button "Pro CHỦ ĐỀ 10 Đồ ăn và thức uống 15 bài 0%" [ref=e235] [cursor=pointer]:
                    - generic [ref=e239]: Pro
                    - generic [ref=e242]: CHỦ ĐỀ 10
                    - strong [ref=e243]: Đồ ăn và thức uống
                    - generic [ref=e244]:
                      - generic [ref=e245]: 15 bài
                      - generic [ref=e247]: 0%
                  - button "Pro CHỦ ĐỀ 11 Nhà ở và các phòng 15 bài 0%" [ref=e248] [cursor=pointer]:
                    - generic [ref=e253]: Pro
                    - generic [ref=e256]: CHỦ ĐỀ 11
                    - strong [ref=e257]: Nhà ở và các phòng
                    - generic [ref=e258]:
                      - generic [ref=e259]: 15 bài
                      - generic [ref=e261]: 0%
                  - button "Pro CHỦ ĐỀ 12 Trường học 15 bài 0%" [ref=e262] [cursor=pointer]:
                    - generic [ref=e266]: Pro
                    - generic [ref=e269]: CHỦ ĐỀ 12
                    - strong [ref=e270]: Trường học
                    - generic [ref=e271]:
                      - generic [ref=e272]: 15 bài
                      - generic [ref=e274]: 0%
                  - button "Pro CHỦ ĐỀ 13 Nghề nghiệp quen thuộc 15 bài 0%" [ref=e275] [cursor=pointer]:
                    - generic [ref=e280]: Pro
                    - generic [ref=e283]: CHỦ ĐỀ 13
                    - strong [ref=e284]: Nghề nghiệp quen thuộc
                    - generic [ref=e285]:
                      - generic [ref=e286]: 15 bài
                      - generic [ref=e288]: 0%
                  - button "Pro CHỦ ĐỀ 14 Hoạt động hằng ngày 15 bài 0%" [ref=e289] [cursor=pointer]:
                    - generic [ref=e297]: Pro
                    - generic [ref=e300]: CHỦ ĐỀ 14
                    - strong [ref=e301]: Hoạt động hằng ngày
                    - generic [ref=e302]:
                      - generic [ref=e303]: 15 bài
                      - generic [ref=e305]: 0%
                  - button "Pro CHỦ ĐỀ 15 Sở thích và thể thao 15 bài 0%" [ref=e306] [cursor=pointer]:
                    - generic [ref=e314]: Pro
                    - generic [ref=e317]: CHỦ ĐỀ 15
                    - strong [ref=e318]: Sở thích và thể thao
                    - generic [ref=e319]:
                      - generic [ref=e320]: 15 bài
                      - generic [ref=e322]: 0%
                  - button "Pro CHỦ ĐỀ 16 Thời tiết và các mùa 15 bài 0%" [ref=e323] [cursor=pointer]:
                    - generic [ref=e327]: Pro
                    - generic [ref=e330]: CHỦ ĐỀ 16
                    - strong [ref=e331]: Thời tiết và các mùa
                    - generic [ref=e332]:
                      - generic [ref=e333]: 15 bài
                      - generic [ref=e335]: 0%
                  - button "Pro CHỦ ĐỀ 17 Địa điểm trong thành phố 15 bài 0%" [ref=e336] [cursor=pointer]:
                    - generic [ref=e341]: Pro
                    - generic [ref=e344]: CHỦ ĐỀ 17
                    - strong [ref=e345]: Địa điểm trong thành phố
                    - generic [ref=e346]:
                      - generic [ref=e347]: 15 bài
                      - generic [ref=e349]: 0%
                  - button "Pro CHỦ ĐỀ 18 Mua đồ và hỏi giá 15 bài 0%" [ref=e350] [cursor=pointer]:
                    - generic [ref=e355]: Pro
                    - generic [ref=e358]: CHỦ ĐỀ 18
                    - strong [ref=e359]: Mua đồ và hỏi giá
                    - generic [ref=e360]:
                      - generic [ref=e361]: 15 bài
                      - generic [ref=e363]: 0%
                  - button "Pro CHỦ ĐỀ 19 Hỏi và nói về vị trí 15 bài 0%" [ref=e364] [cursor=pointer]:
                    - generic [ref=e369]: Pro
                    - generic [ref=e372]: CHỦ ĐỀ 19
                    - strong [ref=e373]: Hỏi và nói về vị trí
                    - generic [ref=e374]:
                      - generic [ref=e375]: 15 bài
                      - generic [ref=e377]: 0%
                  - button "Pro CHỦ ĐỀ 20 Nói về điều mình thích và không thích 15 bài 0%" [ref=e378] [cursor=pointer]:
                    - generic [ref=e382]: Pro
                    - generic [ref=e385]: CHỦ ĐỀ 20
                    - strong [ref=e386]: Nói về điều mình thích và không thích
                    - generic [ref=e387]:
                      - generic [ref=e388]: 15 bài
                      - generic [ref=e390]: 0%
      - navigation "Điều hướng mobile" [ref=e391]:
        - button "Trang chủ" [ref=e392] [cursor=pointer]
        - button "Yêu thích" [ref=e396] [cursor=pointer]
        - button "Tiến độ" [ref=e400] [cursor=pointer]
        - button "Pro" [ref=e404] [cursor=pointer]
        - button "Cá nhân" [ref=e408] [cursor=pointer]
```

# Test source

```ts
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
  128 |   expect(await topics.getByRole('button').count()).toBeGreaterThanOrEqual(8);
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
> 201 |     expect(await page.locator('.floating-book').evaluate(element => getComputedStyle(element).animationName)).toBe('none');
      |                                                 ^ Error: locator.evaluate: Test timeout of 30000ms exceeded.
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