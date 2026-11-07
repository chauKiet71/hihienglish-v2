import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-09-06": '''
Chiếc áo này giá bao nhiêu?|How much is this shirt?|“How much” hỏi giá; “this shirt” chỉ chiếc áo ở gần.
Nó giá mười đô la.|It's ten dollars.|“It's” thay cho chiếc áo; số tiền đứng sau động từ “is”.
Chiếc quần jean kia giá bao nhiêu?|How much are those jeans?|“Jeans” là danh từ số nhiều nên câu hỏi dùng “are”.
Chúng giá hai mươi đô la.|They're twenty dollars.|“They're” thay cho chiếc quần jean được nhắc đến.
Chiếc váy đỏ có đắt không?|Is the red dress expensive?|Đảo “is” lên trước chủ ngữ để hỏi; “expensive” là đắt.
Không, nó khá rẻ.|No, it's quite cheap.|“Quite” chỉ mức độ; “cheap” nghĩa là rẻ.
Bạn có biết giá chiếc áo khoác này không?|Do you know the price of this jacket?|“The price of” chỉ giá của món đồ; “do you know” hỏi người nghe có biết không.
Để tôi xem nhãn giá.|Let me check the price tag.|“Let me” mở đầu lời xin tự làm; “price tag” là nhãn giá.
Nhãn giá ghi ba mươi đô la.|The price tag says thirty dollars.|“Says” dùng khi nói nội dung ghi trên nhãn.
Đôi giày này giá bao nhiêu?|How much are these shoes?|“Shoes” số nhiều nên dùng “these” và “are”.
Đôi giày đang được giảm giá.|The shoes are on sale.|“On sale” nghĩa là đang được bán với giá giảm.
Giá mới là mười lăm đô la.|The new price is fifteen dollars.|“The new price” là giá sau khi thay đổi; dùng “is” vì “price” số ít.
Chiếc áo len này có rẻ hơn không?|Is this sweater cheaper?|“Cheaper” là dạng so sánh hơn của “cheap”.
Có, nó rẻ hơn chiếc áo kia.|Yes, it's cheaper than that one.|“Than” theo sau tính từ so sánh; “that one” thay cho chiếc áo kia.
Tôi chỉ có mười đô la.|I only have ten dollars.|“Only” nhấn mạnh số tiền ít; “have” nghĩa là có.
Bạn có chiếc mũ nào giá dưới mười đô la không?|Do you have a hat for under ten dollars?|“For under ten dollars” chỉ mức giá thấp hơn mười đô la.
Chiếc mũ xanh giá tám đô la.|The blue hat is eight dollars.|Màu “blue” đứng trước “hat”; “is” nối món đồ với giá.
Tôi sẽ lấy chiếc mũ đó.|I'll take that hat.|“I'll take” dùng khi quyết định mua hàng.
Tôi có thể trả bằng thẻ không?|Can I pay by card?|“Can I” hỏi khả năng hoặc xin phép; “pay by card” là trả bằng thẻ.
Được, tổng cộng là tám đô la.|Yes, the total is eight dollars.|“The total” là tổng số tiền phải trả.
''',
    "a1-09-07": '''
Hôm nay tôi mặc đồ đơn giản.|I'm wearing simple clothes today.|“Am wearing” nói trang phục đang mặc; “simple clothes” là đồ đơn giản.
Áo của tôi màu xanh dương.|My shirt is blue.|“My” chỉ sở hữu; “is blue” nói màu của áo.
Nó có tay ngắn.|It has short sleeves.|“It” thay cho áo; “short sleeves” là tay áo ngắn.
Quần của tôi màu đen.|My pants are black.|“Pants” thường là danh từ số nhiều nên dùng “are”.
Chúng hơi rộng.|They're a little loose.|“They're” thay cho quần; “a little” chỉ mức độ nhẹ.
Tôi mang một đôi giày trắng.|I'm wearing a pair of white shoes.|“A pair of” chỉ một đôi; “white” đứng trước “shoes”.
Đôi giày của tôi rất thoải mái.|My shoes are very comfortable.|“Shoes” số nhiều đi với “are”; “comfortable” là thoải mái.
Bạn tôi mặc một chiếc áo sơ mi kẻ sọc.|My friend is wearing a striped shirt.|“Striped” là có sọc và đứng trước danh từ “shirt”.
Áo sơ mi của bạn ấy có màu xanh và trắng.|The shirt is blue and white.|“Blue and white” liệt kê hai màu của chiếc áo.
Bạn ấy đeo một chiếc thắt lưng nâu.|My friend is wearing a brown belt.|“Wear a belt” là đeo thắt lưng; “brown” chỉ màu nâu.
Chiếc váy của chị tôi dài.|My sister's dress is long.|Dấu sở hữu trong “sister's” cho biết chiếc váy thuộc về chị tôi.
Váy có những bông hoa nhỏ.|The dress has small flowers on it.|“Has” nói họa tiết trên váy; “on it” chỉ trên chiếc váy.
Mẹ tôi có một chiếc áo khoác dày.|My mother has a thick coat.|“Thick” đứng trước “coat” để tả áo khoác dày.
Áo khoác của mẹ có túi lớn.|Her coat has big pockets.|“Her” thay cho “my mother’s”; “pockets” là các túi áo.
Chiếc mũ của bố tôi màu xám.|My father's hat is gray.|“Father's” chỉ sở hữu; “gray” là màu xám.
Mũ có vành rộng.|The hat has a wide brim.|“Brim” là vành mũ; “wide” nghĩa là rộng.
Trang phục của bạn trông rất đẹp.|Your outfit looks nice.|“Outfit” chỉ cả bộ trang phục; “looks” diễn tả vẻ ngoài.
Cảm ơn, tôi thích màu này.|Thanks, I like this color.|“This color” chỉ màu vừa được nhắc đến.
Tôi thích chiếc áo mềm này.|I like this soft shirt.|“Soft” đứng trước “shirt” để tả chất vải mềm.
Trang phục của tôi hợp với thời tiết hôm nay.|My clothes are right for today's weather.|“Right for” nghĩa là phù hợp với; “today's” chỉ ngày hôm nay.
''',
    "a1-09-08": '''
Trang phục yêu thích của bạn là gì?|What's your favorite outfit?|“Favorite outfit” là bộ trang phục yêu thích; “what's” hỏi đó là gì.
Tôi thích một chiếc áo phông và quần jean.|I like a T-shirt and jeans.|“And” nối hai món đồ trong bộ trang phục.
Tôi thường mặc chúng vào cuối tuần.|I often wear them on weekends.|“Them” thay cho áo và quần; “often” chỉ tần suất.
Chiếc áo phông yêu thích của tôi màu xanh lá.|My favorite T-shirt is green.|“Favorite” đứng trước danh từ; “is green” nói màu áo.
Nó rất mềm và thoải mái.|It's very soft and comfortable.|“Soft” và “comfortable” cùng mô tả chiếc áo.
Tôi thích đi giày thể thao với quần jean.|I like wearing sneakers with jeans.|“Like wearing” diễn tả sở thích; “with” nối các món đồ mặc cùng nhau.
Bạn thích chiếc váy nào nhất?|Which dress do you like best?|“Which dress” hỏi chọn trong các váy; “best” chỉ thích nhất.
Tôi thích chiếc váy màu vàng nhất.|I like the yellow dress best.|“The yellow dress” chỉ chiếc váy cụ thể; “best” nhấn mạnh sự yêu thích.
Tôi mặc nó vào những dịp đặc biệt.|I wear it on special occasions.|“It” thay cho váy; “on special occasions” là vào dịp đặc biệt.
Mẹ tôi thích chiếc áo khoác màu đỏ.|My mother likes the red coat.|Với “my mother” số ít, động từ hiện tại đơn thêm “s”: “likes”.
Mẹ mặc nó mỗi khi trời lạnh.|She wears it whenever it's cold.|“Whenever” nghĩa là bất cứ khi nào; “wears” đi với “she”.
Bố tôi thích áo sơ mi trắng.|My father likes white shirts.|“White shirts” nói chung về loại áo; không dùng mạo từ.
Bố mặc áo sơ mi đi làm.|He wears shirts to work.|“To work” chỉ nơi đến; “wears” là thói quen của bố.
Em trai tôi thích quần đùi.|My younger brother likes shorts.|“Shorts” là quần đùi và thường ở dạng số nhiều.
Em ấy mặc quần đùi khi chơi bóng đá.|He wears shorts when he plays soccer.|“When” chỉ lúc chơi bóng; hai động từ hiện tại đơn nói thói quen.
Tôi không thích những đôi giày quá chật.|I don't like shoes that are too tight.|“Too tight” nghĩa là quá chật; “that are” bổ nghĩa cho “shoes”.
Tôi thích quần áo dễ mặc.|I like clothes that are easy to wear.|“That are easy to wear” giải thích loại quần áo tôi thích.
Màu yêu thích của tôi là màu xanh dương.|My favorite color is blue.|“Favorite color” là màu yêu thích; “is” nối với tên màu.
Vì thế tôi có nhiều áo màu xanh dương.|That's why I have many blue shirts.|“That's why” nêu kết quả từ sở thích màu sắc.
Tôi thích bộ đồ này vì nó thoải mái.|I like this outfit because it's comfortable.|“Because” đưa ra lý do yêu thích bộ trang phục.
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
