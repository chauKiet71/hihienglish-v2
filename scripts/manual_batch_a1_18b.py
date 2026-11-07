import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-18-03": '''
Tôi muốn mua một quyển vở.|I want to buy a notebook.|“Want to buy” diễn tả món định mua; “a notebook” là một cuốn vở.
Tôi cần một chiếc bút màu xanh.|I need a blue pen.|“Need” chỉ nhu cầu; màu đứng trước danh từ.
Tôi đang tìm một chiếc cặp mới.|I'm looking for a new schoolbag.|“Looking for” nghĩa là đang tìm; “new” tả chiếc cặp.
Bạn muốn mua gì hôm nay?|What would you like to buy today?|“Would you like to buy” hỏi ý muốn lịch sự.
Tôi muốn mua hai quả táo.|I'd like to buy two apples.|“Two” đi với “apples” số nhiều; “I'd like” lịch sự.
Tôi cũng muốn một chai nước.|I'd also like a bottle of water.|“Also” bổ sung món đồ; “a bottle of” chỉ một chai.
Mẹ tôi muốn mua rau ở chợ.|My mother wants to buy vegetables at the market.|“Wants” đi với chủ ngữ số ít; “at the market” chỉ nơi.
Bố tôi muốn mua một tờ báo.|My father wants to buy a newspaper.|“A newspaper” là một tờ báo; “wants to buy” là muốn mua.
Em trai tôi muốn mua một quả bóng.|My younger brother wants to buy a ball.|“A ball” là một quả bóng; “wants” đi với chủ ngữ số ít.
Tôi muốn mua quà cho em ấy.|I want to buy a gift for him.|“For him” chỉ người nhận quà.
Tôi định mua một cuốn sách.|I'm going to buy a book.|“Be going to” diễn tả dự định mua.
Cuốn sách đó ở trên kệ.|That book is on the shelf.|“That” chỉ cuốn sách cụ thể; “on” chỉ trên kệ.
Tôi muốn mua chiếc áo màu trắng này.|I want to buy this white shirt.|“This white shirt” chỉ áo cụ thể ở gần.
Tôi có thể thử nó không?|Can I try it on?|“Try it on” là mặc thử; “it” nằm giữa “try” và “on”.
Tôi không muốn mua chiếc áo quá chật.|I don't want to buy a shirt that's too tight.|“Too tight” là quá chật; “don't want to” phủ định mong muốn.
Chị tôi muốn mua hoa cho mẹ.|My older sister wants to buy flowers for our mother.|“For our mother” chỉ người nhận hoa.
Chúng tôi muốn mua một chiếc bánh sinh nhật.|We want to buy a birthday cake.|“Birthday cake” là bánh sinh nhật; “want to buy” là muốn mua.
Tôi chỉ cần mua một món nữa.|I only need to buy one more thing.|“One more thing” là thêm một món; “only” nhấn mạnh giới hạn.
Hôm nay tôi không mua đồ chơi.|I'm not buying toys today.|“Am not buying” diễn tả quyết định không mua lúc này.
Tôi đã tìm được mọi thứ cần mua.|I've found everything I need to buy.|“I've found” nói đã tìm thấy; “everything” là mọi thứ.
''',
    "a1-18-04": '''
Bạn muốn màu nào?|Which color would you like?|“Which color” hỏi chọn màu; “would you like” lịch sự.
Tôi muốn màu xanh dương.|I'd like blue.|“I'd like” là muốn một cách lịch sự; tên màu đứng một mình.
Chiếc áo này có màu đỏ không?|Do you have this shirt in red?|“In red” hỏi mặt hàng có màu đỏ hay không.
Có, đây là chiếc áo màu đỏ.|Yes, here's the red shirt.|“Here's” dùng khi đưa món hàng; “red” đứng trước “shirt”.
Bạn thích màu đỏ hay màu trắng hơn?|Do you prefer red or white?|“Prefer” hỏi thích hơn; “or” đưa ra hai lựa chọn.
Tôi thích màu trắng hơn.|I prefer white.|“Prefer” chỉ lựa chọn thích hơn trong ngữ cảnh.
Chiếc mũ kia có màu gì?|What color is that hat?|“What color” hỏi màu; “that” chỉ mũ ở xa.
Nó màu vàng.|It's yellow.|“It's” thay cho chiếc mũ; “yellow” là vàng.
Bạn mặc cỡ nào?|What size do you wear?|“What size” hỏi kích cỡ; “wear” là mặc.
Tôi mặc cỡ vừa.|I wear a medium.|“A medium” thay cho món quần áo cỡ vừa.
Bạn có cỡ nhỏ hơn không?|Do you have a smaller size?|“Smaller” là nhỏ hơn, dạng so sánh của “small”.
Có, đây là cỡ nhỏ.|Yes, here's a small.|“A small” là cách gọi tắt cho cỡ nhỏ trong cửa hàng.
Đôi giày này có cỡ ba mươi tám không?|Do you have these shoes in size thirty-eight?|“In size thirty-eight” hỏi giày có cỡ đó không.
Xin lỗi, chúng tôi chỉ còn cỡ bốn mươi.|Sorry, we only have size forty left.|“Only ... left” nghĩa là chỉ còn; “size forty” là cỡ bốn mươi.
Chiếc váy này có quá rộng không?|Is this dress too loose?|“Too loose” nghĩa là rộng quá; đảo “is” để hỏi.
Không, nó vừa với tôi.|No, it fits me.|“Fits” đi với “it” số ít và nghĩa là vừa người.
Bạn cần màu khác không?|Do you need another color?|“Another color” nghĩa là màu khác.
Tôi muốn xem màu xanh lá.|I'd like to see it in green.|“In green” chỉ phiên bản màu xanh lá; “it” thay cho món đồ.
Màu này hợp với bạn.|This color suits you.|“Suits you” nghĩa là hợp với bạn; “this” chỉ màu cụ thể.
Tôi sẽ lấy cỡ vừa màu xanh lá.|I'll take the medium one in green.|“One” thay cho món hàng; “in green” chỉ màu.
''',
    "a1-18-05": '''
Bạn cần mua bao nhiêu chiếc bút?|How many pens do you need to buy?|“How many” hỏi số lượng danh từ đếm được “pens”.
Tôi cần mua ba chiếc bút.|I need to buy three pens.|“Three” đi với “pens” số nhiều.
Tôi muốn hai quyển vở.|I'd like two notebooks.|“Two notebooks” là hai quyển vở; “I'd like” lịch sự.
Bạn cần mấy quả táo?|How many apples do you need?|“How many” hỏi số quả táo đếm được.
Tôi cần bốn quả táo.|I need four apples.|“Four” đi với danh từ số nhiều “apples”.
Cho tôi một chai nước.|One bottle of water, please.|“One bottle of” xác định số lượng nước; “please” lịch sự.
Tôi muốn thêm một chai nữa.|I'd like one more bottle.|“One more” nghĩa là thêm một; “bottle” là chai.
Chúng ta có bao nhiêu chai tất cả?|How many bottles do we have altogether?|“Altogether” nghĩa là tổng cộng.
Chúng ta có hai chai.|We have two bottles.|“Two bottles” là số nhiều.
Mẹ tôi cần nửa ký cà rốt.|My mother needs half a kilo of carrots.|“Half a kilo of” là nửa ký; “carrots” là cà rốt.
Bố tôi mua một ổ bánh mì.|My father buys a loaf of bread.|“A loaf of” là một ổ; “bread” không đếm được.
Chị tôi cần sáu quả trứng.|My older sister needs six eggs.|“Six eggs” là sáu quả trứng; “needs” đi với chủ ngữ số ít.
Bạn cần bao nhiêu gạo?|How much rice do you need?|“How much” hỏi lượng của danh từ không đếm được “rice”.
Tôi cần một túi gạo nhỏ.|I need a small bag of rice.|“A bag of” đếm một túi; “small” tả kích thước.
Tôi muốn hai cốc trà.|I'd like two cups of tea.|“Two cups of” đếm lượng trà theo cốc.
Chúng tôi cần năm chiếc ghế cho bàn.|We need five chairs for the table.|“Five chairs” là số nhiều; “for the table” nêu mục đích.
Chỉ còn một chiếc ghế trong cửa hàng.|There is only one chair left in the store.|“Only one ... left” nghĩa là chỉ còn một chiếc.
Tôi sẽ mua hai chiếc vào ngày mai.|I'll buy two tomorrow.|“Two” thay cho hai chiếc ghế đã nhắc; “I'll” nói dự định.
Hãy kiểm tra lại số lượng trên hóa đơn.|Check the quantities on the receipt.|“Quantities” là số lượng các món; “receipt” là hóa đơn mua hàng.
Đơn hàng của tôi có ba món.|My order has three items.|“Three items” là ba món hàng; “has” đi với “order”.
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
