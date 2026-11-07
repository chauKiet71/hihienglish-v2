import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-09-12": '''
Hãy đọc nhãn trên chiếc áo này.|Read the label on this shirt.|“Read” là câu mệnh lệnh; “on this shirt” chỉ nơi có nhãn.
Nhãn ghi cỡ nhỏ.|The label says small.|“Says” diễn tả thông tin được ghi trên nhãn.
Tôi cần một chiếc áo cỡ vừa.|I need a medium shirt.|“Medium” đứng trước “shirt” để chỉ kích cỡ.
Chiếc áo nào là cỡ vừa?|Which shirt is medium?|“Which shirt” hỏi chọn áo phù hợp trong số những chiếc áo.
Chiếc áo màu trắng là cỡ vừa.|The white shirt is medium.|“White” đứng trước danh từ; “is medium” nói kích cỡ.
Hãy xem nhãn trên quần jean.|Look at the label on the jeans.|“Look at” là nhìn vào; “on the jeans” chỉ vị trí nhãn.
Nhãn ghi cỡ lớn.|The label says large.|“Large” là cỡ lớn; “says” chỉ nội dung nhãn.
Quần jean cỡ lớn có vừa với bạn không?|Do the large jeans fit you?|“Jeans” số nhiều nên dùng “do” và động từ “fit”.
Không, tôi mặc cỡ nhỏ.|No, I wear a small.|“A small” thay cho cỡ nhỏ khi đang nói về quần áo.
Đọc câu trên tấm thẻ này.|Read the sentence on this card.|“On this card” chỉ câu được viết trên thẻ.
Nó ghi: “Tôi đang mặc áo khoác.”|It says, “I'm wearing a jacket.”|“It says” dẫn lời văn bản; “am wearing” chỉ đang mặc.
Bạn đang mặc áo khoác à?|Are you wearing a jacket?|Đảo “are” lên đầu để hỏi về trang phục hiện tại.
Không, tôi đang mặc áo len.|No, I'm wearing a sweater.|“I'm wearing” diễn tả trang phục đang mặc.
Tờ giấy ghi: “Giày cỡ ba mươi tám.”|The paper says, “Size thirty-eight shoes.”|“The paper says” giới thiệu nội dung in trên giấy.
Đôi giày nào là cỡ ba mươi tám?|Which shoes are size thirty-eight?|“Shoes” số nhiều nên đi với “are”.
Đôi giày màu đen là cỡ ba mươi tám.|The black shoes are size thirty-eight.|“Black” chỉ màu giày; “are” đi với “shoes”.
Hãy đọc đoạn văn về Lan.|Read the passage about Lan.|“Passage” là đoạn văn; “about” nêu người được nói đến.
Lan đang mặc áo phông đỏ.|Lan is wearing a red T-shirt.|“Is wearing” chỉ trang phục của Lan lúc này.
Lan mặc cỡ nào?|What size does Lan wear?|“Does” đi với chủ ngữ số ít “Lan”; động từ chính giữ dạng “wear”.
Lan mặc cỡ vừa.|Lan wears a medium.|“Wears” thêm “s” vì chủ ngữ số ít; “a medium” là cỡ vừa.
''',
    "a1-09-13": '''
Hôm nay trời lạnh phải không?|It's cold today, isn't it?|Câu hỏi đuôi “isn't it?” dùng để xác nhận thời tiết.
Đúng vậy, tôi cần một chiếc áo khoác.|Yes, I need a coat.|“Need” chỉ nhu cầu; “a coat” là áo khoác giữ ấm.
Chiếc áo khoác này giá bao nhiêu?|How much is this coat?|“How much” hỏi giá của chiếc áo khoác cụ thể.
Nó giá ba mươi đô la.|It's thirty dollars.|“It's” thay cho áo khoác; giá tiền theo sau “is”.
Giá đó hơi cao đối với tôi.|That's a little expensive for me.|“A little expensive” là hơi đắt; “for me” chỉ đánh giá cá nhân.
Chiếc áo khoác màu xanh rẻ hơn.|The blue coat is cheaper.|“Cheaper” là rẻ hơn; “blue” đứng trước “coat”.
Nó giá bao nhiêu?|How much is it?|“It” thay cho chiếc áo khoác xanh vừa nhắc.
Nó giá hai mươi đô la.|It's twenty dollars.|Cấu trúc “It's + giá tiền” trả lời câu hỏi về giá.
Tôi sẽ thử chiếc áo khoác màu xanh.|I'll try on the blue coat.|“Try on” là mặc thử; “I'll” nêu quyết định.
Trời đang mưa, bạn cần áo mưa không?|It's raining. Do you need a raincoat?|“It's raining” chỉ trời đang mưa; “do you need” hỏi nhu cầu.
Có, áo mưa màu vàng giá bao nhiêu?|Yes. How much is the yellow raincoat?|“The yellow raincoat” chỉ chiếc áo mưa màu vàng cụ thể.
Áo mưa đó giá mười lăm đô la.|That raincoat is fifteen dollars.|“That” trỏ chiếc áo đã nhắc; “is” nối với giá.
Hôm nay trời nóng, bạn muốn mua gì?|It's hot today. What would you like to buy?|“Would you like to buy” hỏi dự định mua một cách lịch sự.
Tôi muốn mua một chiếc áo phông nhẹ.|I'd like to buy a light T-shirt.|“Light” chỉ áo mỏng, nhẹ, hợp trời nóng.
Chiếc áo phông trắng giá mười đô la.|The white T-shirt is ten dollars.|Màu đứng trước danh từ; giá theo sau “is”.
Tôi cũng cần một chiếc mũ.|I also need a hat.|“Also” bổ sung món đồ cần mua.
Chiếc mũ đó giá tám đô la.|That hat is eight dollars.|“That hat” chỉ chiếc mũ đang xem; “is” nêu giá.
Áo phông và mũ tổng cộng bao nhiêu?|How much are the T-shirt and hat together?|Hai món đồ làm chủ ngữ số nhiều nên dùng “are”; “together” là cộng lại.
Tổng cộng là mười tám đô la.|They're eighteen dollars altogether.|“Altogether” nghĩa là tổng cộng; “they're” thay cho hai món đồ.
Tôi sẽ mua cả hai.|I'll buy both.|“Both” chỉ cả hai món hàng vừa nói.
''',
    "a1-09-14": '''
Hãy viết một câu về áo của bạn.|Write a sentence about your shirt.|“Write a sentence” là viết một câu; “about” nêu chủ đề.
Áo của tôi màu trắng.|My shirt is white.|“My” chỉ sở hữu; “is white” nêu màu áo.
Hãy viết màu quần của bạn.|Write the color of your pants.|“The color of” hỏi màu của món đồ cụ thể.
Quần của tôi màu xanh dương.|My pants are blue.|“Pants” thường ở dạng số nhiều nên dùng “are”.
Giày của tôi màu đen.|My shoes are black.|“Shoes” số nhiều đi với “are”; “black” là màu đen.
Áo phông của tôi rất mềm.|My T-shirt is very soft.|“Very” tăng mức độ; “soft” tả chất vải mềm.
Chiếc áo khoác của tôi có hai túi.|My jacket has two pockets.|“Has” đi với chủ ngữ số ít; “pockets” là túi áo.
Tôi thích chiếc mũ màu xanh lá của mình.|I like my green hat.|“My” chỉ sở hữu; “green” đứng trước “hat”.
Chiếc mũ đó nhẹ và thoải mái.|The hat is light and comfortable.|Hai tính từ nối bằng “and” cùng tả chiếc mũ.
Hãy viết về trang phục yêu thích của bạn.|Write about your favorite outfit.|“Favorite outfit” là bộ trang phục yêu thích.
Tôi thích mặc áo phông và quần jean.|I like wearing T-shirts and jeans.|“Like wearing” nói sở thích; danh từ số nhiều chỉ các món đồ nói chung.
Tôi thường mặc bộ đó vào thứ Bảy.|I often wear that outfit on Saturdays.|“Often” chỉ tần suất; “on Saturdays” nói thói quen thứ Bảy.
Em gái tôi thích những chiếc váy màu hồng.|My sister likes pink dresses.|“Likes” thêm “s” với chủ ngữ số ít; “pink” chỉ màu.
Chiếc váy yêu thích của em ấy có hoa.|Her favorite dress has flowers on it.|“Has flowers on it” diễn tả họa tiết hoa trên váy.
Bố tôi thích áo sơ mi màu xanh.|My father likes blue shirts.|Danh từ số nhiều “shirts” nói về loại áo nói chung.
Bố mặc chúng đi làm.|He wears them to work.|“Them” thay cho những chiếc áo; “to work” chỉ nơi đến.
Tôi không thích những chiếc áo quá dày.|I don't like shirts that are too thick.|“Too thick” là quá dày; “that are” bổ nghĩa cho “shirts”.
Tôi thích những chiếc áo nhẹ hơn.|I prefer lighter shirts.|“Prefer” nói thích hơn; “lighter” là nhẹ hơn.
Mùa hè tôi thích đi dép xăng đan.|In summer, I like wearing sandals.|“In summer” chỉ mùa; “sandals” là dép xăng đan.
Tôi thích bộ đồ của mình vì nó đơn giản.|I like my outfit because it's simple.|“Because” nêu lý do; “simple” nghĩa là đơn giản.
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
