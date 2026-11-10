# Instructions

- Following Playwright test failed.
- Explain why, be concise, respect Playwright best practices.
- Provide a snippet of code with the fix, if possible.

# Test info

- Name: scroll.spec.ts >> saved sentence list scrolls to its last item
- Location: tests\scroll.spec.ts:162:1

# Error details

```
Test timeout of 30000ms exceeded.
```

```
Error: locator.click: Test timeout of 30000ms exceeded.
Call log:
  - waiting for getByRole('button', { name: 'Yêu thích 10' })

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
  76  |     await expect(navigation.getByRole("button")).toHaveCount(5);
  77  |     await expect(navigation.getByRole("button", { name: "Pro" })).toBeInViewport();
  78  |     await navigation.getByRole("button", { name: "Pro" }).click();
  79  |     await expect(page).toHaveURL(/\/upgrade$/);
  80  |     await expect(navigation.getByRole("button", { name: "Pro" })).toHaveAttribute("aria-current", "page");
  81  |   });
  82  | 
  83  |   test("practice help scrolls and closing it releases the page", async ({
  84  |     page,
  85  |   }) => {
  86  |     await page.goto("/");
  87  |     await page.getByRole("button", { name: "Bắt đầu hành trình" }).click();
  88  |     await expect(page.locator(".mobile-bottom-nav")).toHaveCount(0);
  89  |     await page.getByRole("button", { name: "Hướng dẫn học" }).click();
  90  |     const help = page.getByRole("dialog", { name: "Một câu, bốn bước nhỏ." });
  91  |     await help.hover();
  92  |     await page.mouse.wheel(0, 700);
  93  |     await expect
  94  |       .poll(() => help.evaluate((element) => element.scrollTop))
  95  |       .toBeGreaterThan(0);
  96  |     await expect(page.locator(".help-footnote")).toBeInViewport();
  97  |     await page.screenshot({ path: "docs/evidence/scroll-mobile-help.png" });
  98  |     await page.keyboard.press("Escape");
  99  |     await expect(help).toHaveCount(0);
  100 |     expect(
  101 |       await page
  102 |         .locator(".app-body")
  103 |         .evaluate((element) => (element as HTMLElement).inert),
  104 |     ).toBe(false);
  105 |     await page.mouse.move(190, 260);
  106 |     await page.mouse.wheel(0, 700);
  107 |     await expect
  108 |       .poll(() => page.evaluate(() => window.scrollY))
  109 |       .toBeGreaterThan(0);
  110 |   });
  111 | 
  112 |   test("bottom navigation adapts to breakpoints; level tabs scroll horizontally", async ({
  113 |     page,
  114 |   }) => {
  115 |     await page.goto("/");
  116 |     await page.getByRole("navigation", { name: "Điều hướng mobile" }).getByRole("button", { name: "Tiến độ" }).click();
  117 |     await expect(page.getByRole("heading", { level: 1 })).toContainText(
  118 |       "Mỗi bước đều đáng kể",
  119 |     );
  120 |     expect(
  121 |       await page
  122 |         .locator("body")
  123 |         .evaluate((element) => getComputedStyle(element).position),
  124 |     ).toBe("static");
  125 |     await page.mouse.move(190, 260);
  126 |     await page.mouse.wheel(0, 500);
  127 |     await expect
  128 |       .poll(() => page.evaluate(() => window.scrollY))
  129 |       .toBeGreaterThan(0);
  130 |     await page.evaluate(() => window.scrollTo(0, 0));
  131 |     await page.setViewportSize({ width: 1024, height: 600 });
  132 |     await expect(page.locator(".sidebar")).toBeVisible();
  133 |     await expect(page.locator(".mobile-bottom-nav")).toHaveCount(0);
  134 |     await expect
  135 |       .poll(() =>
  136 |         page
  137 |           .locator("body")
  138 |           .evaluate((element) => getComputedStyle(element).position),
  139 |       )
  140 |       .toBe("static");
  141 |     expect(
  142 |       await page
  143 |         .locator(".app-body")
  144 |         .evaluate((element) => (element as HTMLElement).inert),
  145 |     ).toBe(false);
  146 |     await page.setViewportSize({ width: 390, height: 844 });
  147 |     await page.reload();
  148 |     await expect(page.getByRole("navigation", { name: "Điều hướng mobile" })).toBeVisible();
  149 |     const tabs = page.getByRole("tablist");
  150 |     await tabs.hover();
  151 |     await page.mouse.wheel(600, 0);
  152 |     await expect
  153 |       .poll(() => tabs.evaluate((element) => element.scrollLeft))
  154 |       .toBeGreaterThan(0);
  155 |     await expect(
  156 |       page.getByRole("tab", { name: "C2 Thành thạo" }),
  157 |     ).toBeInViewport();
  158 |     await page.screenshot({ path: "docs/evidence/scroll-mobile-levels.png" });
  159 |   });
  160 | });
  161 | 
  162 | test("saved sentence list scrolls to its last item", async ({ page }) => {
  163 |   await page.setViewportSize({ width: 1280, height: 600 });
  164 |   await page.addInitScript(() =>
  165 |     localStorage.setItem(
  166 |       "hihi-english-v1",
  167 |       JSON.stringify({
  168 |         saved: Array.from(
  169 |           { length: 10 },
  170 |           (_, index) => `a1-hello-${index + 1}`,
  171 |         ),
  172 |       }),
  173 |     ),
  174 |   );
  175 |   await page.goto("/");
> 176 |   await page.getByRole("button", { name: "Yêu thích 10" }).click();
      |                                                            ^ Error: locator.click: Test timeout of 30000ms exceeded.
  177 |   await page.locator(".saved-card").first().hover();
  178 |   await page.mouse.wheel(0, 3000);
  179 |   await expect(page.locator(".saved-card").last()).toBeInViewport();
  180 |   await page.screenshot({ path: "docs/evidence/scroll-desktop-saved.png" });
  181 | });
  182 | 
```