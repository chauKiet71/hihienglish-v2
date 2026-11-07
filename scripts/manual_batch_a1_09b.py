import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-09-03": '''
Bạn mặc cỡ nào?|What size do you wear?|“What size” hỏi kích cỡ; “do you wear” hỏi cỡ quần áo thường mặc.
Tôi mặc cỡ nhỏ.|I wear a small.|“A small” thay cho “a small size” khi ngữ cảnh là quần áo.
Chiếc áo này có cỡ vừa không?|Do you have this shirt in medium?|“In medium” hỏi mặt hàng đó có cỡ vừa hay không.
Có, chúng tôi có cỡ vừa.|Yes, we have it in medium.|“It” thay cho chiếc áo đã nhắc; “in medium” chỉ kích cỡ.
Tôi muốn thử cỡ lớn.|I'd like to try a large.|“I'd like to” diễn đạt mong muốn lịch sự; “a large” là cỡ lớn.
Cỡ này quá nhỏ đối với tôi.|This size is too small for me.|“Too small” nghĩa là nhỏ quá mức; “for me” cho biết người mặc.
Cỡ kia có vừa với bạn không?|Does that size fit you?|“Does” tạo câu hỏi hiện tại đơn; “fit” nghĩa là vừa người.
Có, nó vừa với tôi.|Yes, it fits me.|Với chủ ngữ “it”, động từ hiện tại đơn thêm “s”: “fits”.
Chiếc váy này hơi rộng.|This dress is a little loose.|“A little” chỉ mức độ nhẹ; “loose” là rộng, không ôm người.
Bạn có cỡ nhỏ hơn không?|Do you have a smaller size?|“Smaller” là dạng so sánh hơn của “small”.
Chiếc quần này dài quá.|These pants are too long.|“Pants” là danh từ số nhiều nên đi với “these” và “are”.
Tôi cần một chiếc quần ngắn hơn.|I need a shorter pair of pants.|“A pair of pants” chỉ một chiếc quần; “shorter” nghĩa là ngắn hơn.
Đôi giày này có vừa chân bạn không?|Do these shoes fit you?|“Shoes” số nhiều nên dùng “these” và động từ “fit”.
Không, chúng hơi chật.|No, they're a little tight.|“They're” thay cho đôi giày; “tight” nghĩa là chật.
Bạn đi giày cỡ bao nhiêu?|What shoe size do you wear?|“Shoe size” là cỡ giày; “what” hỏi số cỡ.
Tôi đi giày cỡ ba mươi tám.|I wear size thirty-eight shoes.|Số cỡ đứng trước “shoes” trong cách nói này.
Bạn có đôi này cỡ ba mươi tám không?|Do you have these in size thirty-eight?|“These” thay cho đôi giày; “in size thirty-eight” chỉ cỡ cần tìm.
Cỡ này vừa khít.|This size fits perfectly.|“Fits” đi với chủ ngữ số ít “this size”; “perfectly” nghĩa là rất vừa.
Tôi sẽ lấy cỡ này.|I'll take this size.|“I'll take” dùng khi quyết định mua; “this size” là cỡ đã thử.
Tôi muốn đổi sang cỡ lớn hơn.|I'd like to exchange it for a larger size.|“Exchange it for” nghĩa là đổi món này lấy món khác; “larger” là lớn hơn.
''',
    "a1-09-04": '''
Hôm nay bạn đang mặc gì?|What are you wearing today?|Hiện tại tiếp diễn “are wearing” hỏi trang phục đang mặc lúc này.
Tôi đang mặc một chiếc áo phông trắng.|I'm wearing a white T-shirt.|“Am wearing” diễn tả việc đang mặc; màu “white” đứng trước danh từ.
Tôi cũng đang mặc quần jean xanh.|I'm also wearing blue jeans.|“Also” nghĩa là cũng; “jeans” thường ở dạng số nhiều.
Bạn đang đi giày gì?|What shoes are you wearing?|“What shoes” hỏi loại giày; “are wearing” chỉ hiện tại.
Tôi đang đi giày thể thao màu đen.|I'm wearing black sneakers.|“Sneakers” là giày thể thao; “black” đứng trước danh từ.
Em gái tôi đang mặc một chiếc váy đỏ.|My sister is wearing a red dress.|Chủ ngữ số ít “my sister” đi với “is wearing”.
Anh ấy đang đội mũ xanh.|He's wearing a blue hat.|“Wear a hat” diễn tả việc đội mũ trong tiếng Anh.
Mẹ tôi đang đeo một chiếc khăn quàng cổ.|My mother is wearing a scarf.|“Wear a scarf” là quàng hoặc đeo khăn trên người.
Bạn có đang mặc áo khoác không?|Are you wearing a jacket?|Đảo “are” lên trước “you” để hỏi về việc đang mặc.
Không, tôi không mặc áo khoác.|No, I'm not wearing a jacket.|“Am not wearing” phủ định hiện tại tiếp diễn.
Bố tôi đang mặc áo sơ mi trắng.|My father is wearing a white shirt.|“Is wearing” đi với chủ ngữ số ít “my father”.
Ông ấy đang mặc quần dài màu xám.|He's wearing gray trousers.|“Trousers” là quần dài và thường ở dạng số nhiều.
Các bạn đang mặc đồng phục à?|Are you wearing uniforms?|“Are you wearing” hỏi trang phục hiện tại; “uniforms” chỉ nhiều bộ đồng phục.
Vâng, chúng tôi đang mặc đồng phục học sinh.|Yes, we're wearing school uniforms.|“We're wearing” dùng cho “we”; “school uniforms” là đồng phục học sinh.
Chiếc áo tôi đang mặc có màu vàng.|The shirt I'm wearing is yellow.|“I'm wearing” bổ nghĩa cho “the shirt”; “is yellow” nói màu áo.
Bạn đang đeo găng tay à?|Are you wearing gloves?|“Wear gloves” là đeo găng tay; “gloves” số nhiều.
Tôi đang đi tất màu trắng.|I'm wearing white socks.|“Wear socks” là mang tất; “socks” số nhiều.
Cô ấy đang mặc một chiếc áo len ấm.|She's wearing a warm sweater.|“Warm” đứng trước “sweater” để tả chiếc áo len.
Hôm nay chúng tôi đều mặc đồ màu xanh.|We're all wearing blue today.|“All” nói tất cả chúng tôi; “wearing blue” chỉ trang phục màu xanh.
Tôi không mặc chiếc áo cũ đó hôm nay.|I'm not wearing that old shirt today.|“Not wearing” phủ định việc đang mặc; “that old shirt” chỉ áo cụ thể.
''',
    "a1-09-05": '''
Hôm nay trời lạnh.|It's cold today.|“It” là chủ ngữ giả khi nói thời tiết; “cold” nghĩa là lạnh.
Hãy mặc áo khoác vào.|Put on a jacket.|“Put on” nhấn mạnh hành động mặc áo vào.
Tôi sẽ mặc một chiếc áo len.|I'll wear a sweater.|“I'll” diễn đạt quyết định; “wear” nói món đồ sẽ mặc.
Bạn cần một chiếc khăn quàng cổ không?|Do you need a scarf?|“Do you need” hỏi nhu cầu; “a scarf” là một chiếc khăn.
Có, cổ tôi lạnh.|Yes, my neck is cold.|“My neck” là cổ của tôi; “is cold” nói cảm giác lạnh.
Trời đang mưa.|It's raining.|“It's raining” là cách nói thời tiết đang mưa.
Hãy mặc áo mưa của bạn.|Put on your raincoat.|“Put on” chỉ hành động mặc vào; “your raincoat” là áo mưa của bạn.
Tôi sẽ đi ủng khi trời mưa.|I'll wear boots when it rains.|“When it rains” nói lúc trời mưa; “boots” là ủng.
Hôm nay trời rất nóng.|It's very hot today.|“Very” tăng mức độ cho tính từ “hot”.
Tôi muốn mặc áo phông mỏng.|I want to wear a light T-shirt.|“Light” ở đây chỉ chất liệu mỏng, nhẹ; “want to wear” là muốn mặc.
Đừng mặc chiếc áo khoác dày đó.|Don't wear that thick coat.|“Don't” mở đầu câu khuyên không làm; “thick” nghĩa là dày.
Tôi sẽ mặc quần đùi.|I'll wear shorts.|“Shorts” là quần đùi, thường ở dạng số nhiều.
Trời nắng, hãy đội mũ nhé.|It's sunny, so wear a hat.|“So” nối thời tiết nắng với lời khuyên đội mũ.
Tôi cần kính râm.|I need sunglasses.|“Sunglasses” là kính râm, danh từ số nhiều.
Buổi sáng trời mát.|It's cool in the morning.|“Cool” là mát; “in the morning” chỉ thời gian buổi sáng.
Tôi sẽ mang theo một chiếc áo khoác nhẹ.|I'll bring a light jacket.|“Bring” là mang theo; “light jacket” là áo khoác mỏng.
Trời có tuyết ở đây không?|Does it snow here?|“Does it snow” hỏi hiện tượng tuyết rơi ở nơi này.
Có, hãy đeo găng tay.|Yes, wear gloves.|“Wear gloves” là đeo găng tay để giữ ấm.
Thời tiết ấm nên tôi không cần áo len.|It's warm, so I don't need a sweater.|“So” chỉ kết quả; “don't need” nghĩa là không cần.
Hãy xem thời tiết trước khi chọn quần áo.|Check the weather before you choose your clothes.|“Before” nối hai hành động theo thứ tự thời gian.
''',
}

lessons = {lesson["id"]: lesson for lesson in load_catalog()}
for lesson_id, raw in RAW.items():
    rows = []
    for line in raw.strip().splitlines():
        fields = line.split("|")
        if len(fields) != 3:
            raise ValueError(f"Wrong field count in {lesson_id}: {line}")
        rows.append(dict(zip(("vi", "en", "explanation"), fields)))
    data = validate({"sentences": rows}, lessons[lesson_id])
    path = Path(__file__).resolve().parents[1] / "content" / "lessons" / "a1" / f"{lesson_id}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(lesson_id, len(rows))
