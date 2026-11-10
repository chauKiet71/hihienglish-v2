# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: browser.spec.ts >> desktop: live matching, reveal, completion, sound, drafts and saved review
- Location: tests\browser.spec.ts:14:1

# Error details

```
Test timeout of 30000ms exceeded.
```

```
Error: locator.click: Test timeout of 30000ms exceeded.
Call log:
  - waiting for getByRole('group', { name: 'Chủ đề cấp độ A1' }).getByRole('button', { name: /Bài học trước đây/ })

```

# Page snapshot

```yaml
- generic [active] [ref=e1]:
  - button "Open Next.js Dev Tools" [ref=e7] [cursor=pointer]
  - alert [ref=e11]
  - generic [ref=e12]:
    - link "Đến nội dung chính" [ref=e13] [cursor=pointer]:
      - /url: "#main-content"
    - complementary "Điều hướng chính" [ref=e14]:
      - button "Hihi English — trang bài học" [ref=e15] [cursor=pointer]:
        - generic [aria-hidden] [ref=e17]:
          - text: hihi
          - generic [ref=e18]: english
          - generic [ref=e19]: .
      - navigation [ref=e20]:
        - button "Trang chủ" [ref=e21] [cursor=pointer]
        - button "Yêu thích 0" [ref=e25] [cursor=pointer]:
          - text: Yêu thích
          - generic [ref=e28]: "0"
        - button "Tiến độ của tôi" [ref=e29] [cursor=pointer]
        - button "Cá nhân" [ref=e32] [cursor=pointer]
      - generic "Khám phá các gói Pro" [ref=e36]:
        - generic [ref=e46]:
          - text: Nâng cấp
          - generic [ref=e47]: Pro
        - paragraph [ref=e48]: Học không giới hạn cùng HihiEnglish
        - button "Nâng cấp ngay" [ref=e49] [cursor=pointer]
    - generic [ref=e52]:
      - banner [ref=e53]:
        - generic [ref=e54]:
          - generic "Số ngày học liên tiếp" [ref=e55]:
            - text: "0"
            - generic [ref=e58]: ngày liên tiếp
          - button "Tắt âm thanh chúc mừng" [pressed] [ref=e60] [cursor=pointer]
          - button "Đăng nhập" [ref=e65] [cursor=pointer]
      - main [ref=e66]:
        - generic [ref=e67]:
          - region "Bắt đầu học" [ref=e68]:
            - generic [ref=e69]:
              - generic [ref=e70]: Nhỏ mỗi ngày, lớn tương lai
              - heading "Mở một bài học. Mở thêm một khả năng." [level=2] [ref=e75]:
                - generic [ref=e76]:
                  - generic [ref=e77]: Mở
                  - generic [ref=e78]: một
                  - generic [ref=e79]: bài
                  - generic [ref=e80]: học.
                - generic [ref=e81]:
                  - generic [ref=e82]: Mở
                  - generic [ref=e83]: thêm
                  - generic [ref=e84]: một
                  - generic [ref=e85]: khả năng.
              - paragraph [ref=e87]: Từ “Hello” đầu tiên đến những ý tưởng lớn. Dịch từng câu, gõ từng từ, thấy mình tiến bộ mỗi ngày.
              - button [ref=e88] [cursor=pointer]
              - generic [ref=e92]:
                - generic [ref=e94]: 0%
                - generic [ref=e95]:
                  - generic [ref=e96]: Bắt đầu · A1 · Chủ đề 01
                  - strong [ref=e97]: Bài 1 · Chào khi gặp mặt
                  - emphasis [ref=e98]: 0/20 câu đã hoàn thành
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
          - region [ref=e99]:
            - generic [ref=e100]:
              - generic [ref=e101]:
                - heading "Lộ trình của bạn" [level=2] [ref=e102]
                - paragraph [ref=e103]: Sáu cấp độ từ người mới bắt đầu đến thành thạo. Chọn một cấp để xem chủ đề.
              - generic [ref=e104]: Lộ trình A1 → C2
            - tablist "Cấp độ tiếng Anh" [ref=e107]:
              - tab "A1 Khởi đầu" [selected] [ref=e108] [cursor=pointer]:
                - generic [aria-hidden] [ref=e109]: Bạn đang ở đây
                - generic [ref=e111]: A1
                - strong [aria-hidden] [ref=e115]: A1
                - generic [aria-hidden] [ref=e116]: Khởi đầu
                - generic [aria-hidden] [ref=e118]: 0% · 300 bài
              - tab "A2 Cơ bản" [ref=e119] [cursor=pointer]:
                - generic [ref=e121]: A2
                - strong [aria-hidden] [ref=e125]: A2
                - generic [aria-hidden] [ref=e126]: Cơ bản
                - generic [aria-hidden] [ref=e128]: 0% · 137 bài
              - tab "B1 Trung cấp" [ref=e129] [cursor=pointer]:
                - generic [ref=e131]: B1
                - strong [aria-hidden] [ref=e135]: B1
                - generic [aria-hidden] [ref=e136]: Trung cấp
                - generic [aria-hidden] [ref=e138]: 0% · 180 bài
              - tab "B2 Trên trung cấp" [ref=e139] [cursor=pointer]:
                - generic [ref=e141]: B2
                - strong [aria-hidden] [ref=e145]: B2
                - generic [aria-hidden] [ref=e146]: Trên trung cấp
                - generic [aria-hidden] [ref=e148]: 0% · 300 bài
              - tab "C1 Nâng cao" [ref=e149] [cursor=pointer]:
                - generic [ref=e151]: C1
                - strong [aria-hidden] [ref=e155]: C1
                - generic [aria-hidden] [ref=e156]: Nâng cao
                - generic [aria-hidden] [ref=e158]: 0% · 60 bài
              - tab "C2 Thành thạo" [ref=e159] [cursor=pointer]:
                - generic [ref=e161]: C2
                - strong [aria-hidden] [ref=e165]: C2
                - generic [aria-hidden] [ref=e166]: Thành thạo
                - generic [aria-hidden] [ref=e168]: 0% · 60 bài
            - tabpanel "A1 Khởi đầu" [ref=e177]:
              - generic [ref=e178]:
                - heading "Chủ đề cấp độ A1" [level=3] [ref=e179]
                - group "Chủ đề cấp độ A1" [ref=e180]:
                  - button "CHỦ ĐỀ 01 Chào hỏi và giới thiệu bản thân 15 bài 0%" [ref=e181] [cursor=pointer]:
                    - generic [ref=e185]: CHỦ ĐỀ 01
                    - strong [ref=e186]: Chào hỏi và giới thiệu bản thân
                    - generic [ref=e187]:
                      - generic [ref=e188]: 15 bài
                      - generic [ref=e190]: 0%
                  - button "CHỦ ĐỀ 02 Bảng chữ cái và đánh vần 15 bài 0%" [ref=e191] [cursor=pointer]:
                    - generic [ref=e193]: Aa
                    - generic [ref=e194]: CHỦ ĐỀ 02
                    - strong [ref=e195]: Bảng chữ cái và đánh vần
                    - generic [ref=e196]:
                      - generic [ref=e197]: 15 bài
                      - generic [ref=e199]: 0%
                  - button "CHỦ ĐỀ 03 Số đếm, ngày và giờ 15 bài 0%" [ref=e200] [cursor=pointer]:
                    - generic [ref=e205]: CHỦ ĐỀ 03
                    - strong [ref=e206]: Số đếm, ngày và giờ
                    - generic [ref=e207]:
                      - generic [ref=e208]: 15 bài
                      - generic [ref=e210]: 0%
                  - button "CHỦ ĐỀ 04 Gia đình 15 bài 0%" [ref=e211] [cursor=pointer]:
                    - generic [ref=e218]: CHỦ ĐỀ 04
                    - strong [ref=e219]: Gia đình
                    - generic [ref=e220]:
                      - generic [ref=e221]: 15 bài
                      - generic [ref=e223]: 0%
                  - button "CHỦ ĐỀ 05 Bạn bè 15 bài 0%" [ref=e224] [cursor=pointer]:
                    - generic [ref=e229]: CHỦ ĐỀ 05
                    - strong [ref=e230]: Bạn bè
                    - generic [ref=e231]:
                      - generic [ref=e232]: 15 bài
                      - generic [ref=e234]: 0%
                  - button "CHỦ ĐỀ 06 Đồ vật trong lớp học 15 bài 0%" [ref=e235] [cursor=pointer]:
                    - generic [ref=e240]: CHỦ ĐỀ 06
                    - strong [ref=e241]: Đồ vật trong lớp học
                    - generic [ref=e242]:
                      - generic [ref=e243]: 15 bài
                      - generic [ref=e245]: 0%
                  - button "CHỦ ĐỀ 07 Màu sắc và hình dạng 15 bài 0%" [ref=e246] [cursor=pointer]:
                    - generic [ref=e252]: CHỦ ĐỀ 07
                    - strong [ref=e253]: Màu sắc và hình dạng
                    - generic [ref=e254]:
                      - generic [ref=e255]: 15 bài
                      - generic [ref=e257]: 0%
                  - button "CHỦ ĐỀ 08 Cơ thể người 15 bài 0%" [ref=e258] [cursor=pointer]:
                    - generic [ref=e262]: CHỦ ĐỀ 08
                    - strong [ref=e263]: Cơ thể người
                    - generic [ref=e264]:
                      - generic [ref=e265]: 15 bài
                      - generic [ref=e267]: 0%
                  - button "CHỦ ĐỀ 09 Quần áo 15 bài 0%" [ref=e268] [cursor=pointer]:
                    - generic [ref=e272]: CHỦ ĐỀ 09
                    - strong [ref=e273]: Quần áo
                    - generic [ref=e274]:
                      - generic [ref=e275]: 15 bài
                      - generic [ref=e277]: 0%
                  - button "Pro CHỦ ĐỀ 10 Đồ ăn và thức uống 15 bài 0%" [ref=e278] [cursor=pointer]:
                    - generic [ref=e282]: Pro
                    - generic [ref=e285]: CHỦ ĐỀ 10
                    - strong [ref=e286]: Đồ ăn và thức uống
                    - generic [ref=e287]:
                      - generic [ref=e288]: 15 bài
                      - generic [ref=e290]: 0%
                  - button "Pro CHỦ ĐỀ 11 Nhà ở và các phòng 15 bài 0%" [ref=e291] [cursor=pointer]:
                    - generic [ref=e296]: Pro
                    - generic [ref=e299]: CHỦ ĐỀ 11
                    - strong [ref=e300]: Nhà ở và các phòng
                    - generic [ref=e301]:
                      - generic [ref=e302]: 15 bài
                      - generic [ref=e304]: 0%
                  - button "Pro CHỦ ĐỀ 12 Trường học 15 bài 0%" [ref=e305] [cursor=pointer]:
                    - generic [ref=e309]: Pro
                    - generic [ref=e312]: CHỦ ĐỀ 12
                    - strong [ref=e313]: Trường học
                    - generic [ref=e314]:
                      - generic [ref=e315]: 15 bài
                      - generic [ref=e317]: 0%
                  - button "Pro CHỦ ĐỀ 13 Nghề nghiệp quen thuộc 15 bài 0%" [ref=e318] [cursor=pointer]:
                    - generic [ref=e323]: Pro
                    - generic [ref=e326]: CHỦ ĐỀ 13
                    - strong [ref=e327]: Nghề nghiệp quen thuộc
                    - generic [ref=e328]:
                      - generic [ref=e329]: 15 bài
                      - generic [ref=e331]: 0%
                  - button "Pro CHỦ ĐỀ 14 Hoạt động hằng ngày 15 bài 0%" [ref=e332] [cursor=pointer]:
                    - generic [ref=e340]: Pro
                    - generic [ref=e343]: CHỦ ĐỀ 14
                    - strong [ref=e344]: Hoạt động hằng ngày
                    - generic [ref=e345]:
                      - generic [ref=e346]: 15 bài
                      - generic [ref=e348]: 0%
                  - button "Pro CHỦ ĐỀ 15 Sở thích và thể thao 15 bài 0%" [ref=e349] [cursor=pointer]:
                    - generic [ref=e357]: Pro
                    - generic [ref=e360]: CHỦ ĐỀ 15
                    - strong [ref=e361]: Sở thích và thể thao
                    - generic [ref=e362]:
                      - generic [ref=e363]: 15 bài
                      - generic [ref=e365]: 0%
                  - button "Pro CHỦ ĐỀ 16 Thời tiết và các mùa 15 bài 0%" [ref=e366] [cursor=pointer]:
                    - generic [ref=e370]: Pro
                    - generic [ref=e373]: CHỦ ĐỀ 16
                    - strong [ref=e374]: Thời tiết và các mùa
                    - generic [ref=e375]:
                      - generic [ref=e376]: 15 bài
                      - generic [ref=e378]: 0%
                  - button "Pro CHỦ ĐỀ 17 Địa điểm trong thành phố 15 bài 0%" [ref=e379] [cursor=pointer]:
                    - generic [ref=e384]: Pro
                    - generic [ref=e387]: CHỦ ĐỀ 17
                    - strong [ref=e388]: Địa điểm trong thành phố
                    - generic [ref=e389]:
                      - generic [ref=e390]: 15 bài
                      - generic [ref=e392]: 0%
                  - button "Pro CHỦ ĐỀ 18 Mua đồ và hỏi giá 15 bài 0%" [ref=e393] [cursor=pointer]:
                    - generic [ref=e398]: Pro
                    - generic [ref=e401]: CHỦ ĐỀ 18
                    - strong [ref=e402]: Mua đồ và hỏi giá
                    - generic [ref=e403]:
                      - generic [ref=e404]: 15 bài
                      - generic [ref=e406]: 0%
                  - button "Pro CHỦ ĐỀ 19 Hỏi và nói về vị trí 15 bài 0%" [ref=e407] [cursor=pointer]:
                    - generic [ref=e412]: Pro
                    - generic [ref=e415]: CHỦ ĐỀ 19
                    - strong [ref=e416]: Hỏi và nói về vị trí
                    - generic [ref=e417]:
                      - generic [ref=e418]: 15 bài
                      - generic [ref=e420]: 0%
                  - button "Pro CHỦ ĐỀ 20 Nói về điều mình thích và không thích 15 bài 0%" [ref=e421] [cursor=pointer]:
                    - generic [ref=e425]: Pro
                    - generic [ref=e428]: CHỦ ĐỀ 20
                    - strong [ref=e429]: Nói về điều mình thích và không thích
                    - generic [ref=e430]:
                      - generic [ref=e431]: 15 bài
                      - generic [ref=e433]: 0%
```

# Test source

```ts
  1   | import { test, expect } from '@playwright/test';
  2   | 
  3   | async function hasPaintedCelebration(page: import('@playwright/test').Page) {
  4   |   return page.locator('.celebration-confetti').evaluate(element => {
  5   |     const canvas = element as HTMLCanvasElement;
  6   |     const context = canvas.getContext('2d');
  7   |     if (!context) return false;
  8   |     const pixels = context.getImageData(0, 0, canvas.width, canvas.height).data;
  9   |     for (let index = 3; index < pixels.length; index += 4) if (pixels[index] > 0) return true;
  10  |     return false;
  11  |   });
  12  | }
  13  | 
  14  | test('desktop: live matching, reveal, completion, sound, drafts and saved review', async ({ page }) => {
  15  |   await page.emulateMedia({ reducedMotion: 'no-preference' });
  16  |   await page.addInitScript(() => {
  17  |     const target = window as unknown as { chimeNotes: number };
  18  |     target.chimeNotes = 0;
  19  |     const original = AudioContext.prototype.createOscillator;
  20  |     AudioContext.prototype.createOscillator = function () {
  21  |       target.chimeNotes++;
  22  |       return original.call(this);
  23  |     };
  24  |   });
  25  |   await page.goto('/');
  26  |   await page.evaluate(() => document.fonts.ready);
  27  |   await page.screenshot({ path: 'docs/evidence/desktop-final.png' });
> 28  |   await page.getByRole('group', { name: 'Chủ đề cấp độ A1' }).getByRole('button', { name: /Bài học trước đây/ }).click();
      |                                                                                                                  ^ Error: locator.click: Test timeout of 30000ms exceeded.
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
  128 |   expect(await topics.getByRole('button').count()).toBeGreaterThanOrEqual(8);
```