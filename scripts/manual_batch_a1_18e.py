import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-18-12": '''
Hãy đọc danh sách mua hàng của An.|Read An's shopping list.|“An's” chỉ sở hữu; “shopping list” là danh sách mua hàng.
An muốn mua một chiếc áo phông.|An wants to buy a T-shirt.|“Wants” đi với chủ ngữ số ít; “to buy” chỉ món định mua.
An thích áo màu gì?|What color shirt does An like?|“What color” hỏi màu; sau “does” dùng “like”.
Danh sách ghi áo màu xanh.|The list says a blue shirt.|“Says” diễn tả nội dung ghi trên danh sách.
An cần cỡ nào?|What size does An need?|“What size” hỏi kích cỡ; sau “does” dùng “need”.
An cần cỡ vừa.|An needs a medium.|“Needs” đi với An số ít; “a medium” là cỡ vừa.
Hãy chọn chiếc áo phù hợp.|Choose the right shirt.|“Right shirt” là chiếc áo đúng yêu cầu; “choose” là chọn.
Chiếc áo xanh cỡ vừa phù hợp.|The blue shirt in medium is the right one.|“In medium” chỉ cỡ; “the right one” là chiếc phù hợp.
Hãy đọc thẻ mua hàng của Bình.|Read Binh's shopping card.|“Shopping card” là thẻ ghi nhu cầu mua; “Binh's” chỉ sở hữu.
Bình muốn mua giày màu đen.|Binh wants to buy black shoes.|“Black” đứng trước “shoes”; “wants to buy” là muốn mua.
Bình đi giày cỡ ba mươi tám.|Binh wears size thirty-eight shoes.|“Size thirty-eight” nêu cỡ giày.
Đôi giày trắng có phù hợp không?|Are the white shoes right for him?|“Right for him” nghĩa là phù hợp với Bình; đảo “are” để hỏi.
Không, Bình muốn giày màu đen.|No, Binh wants black shoes.|“No” phủ định; “black shoes” nêu màu đúng.
Hãy xem hai nhãn giày.|Look at the two shoe labels.|“Two labels” số nhiều; “shoe” đứng trước “labels” để chỉ loại nhãn.
Nhãn đầu ghi cỡ ba mươi bảy.|The first label says size thirty-seven.|“First” là thứ nhất; “says” dẫn nội dung nhãn.
Nhãn thứ hai ghi cỡ ba mươi tám.|The second label says size thirty-eight.|“Second” là thứ hai; “says” dẫn cỡ.
Hãy chọn nhãn thứ hai.|Choose the second label.|“Second label” là nhãn thứ hai, phù hợp với yêu cầu.
An và Bình muốn mua cùng một món không?|Do An and Binh want to buy the same item?|“The same item” là cùng một món; hai người đi với “do”.
Không, An muốn áo còn Bình muốn giày.|No, An wants a shirt, and Binh wants shoes.|“And” nối hai nhu cầu khác nhau; “wants” đi với từng người.
Hãy viết màu và cỡ của từng món.|Write the color and size of each item.|“Each item” là từng món; “color and size” là màu và cỡ.
''',
    "a1-18-13": '''
Bạn cần mua bao nhiêu quả táo?|How many apples do you need to buy?|“How many” hỏi số quả đếm được.
Tôi cần ba quả táo.|I need three apples.|“Three” đi với “apples” số nhiều.
Bạn thích táo đỏ hay táo xanh?|Do you prefer red apples or green apples?|“Or” đưa ra hai lựa chọn; màu đứng trước danh từ.
Tôi chọn táo đỏ.|I'll take the red apples.|“I'll take” dùng khi quyết định mua.
Bạn cần bao nhiêu quyển vở?|How many notebooks do you need?|“How many” hỏi số lượng “notebooks” đếm được.
Tôi cần hai quyển vở.|I need two notebooks.|“Two” đi với danh từ số nhiều.
Bạn muốn vở nhỏ hay vở lớn?|Would you like small or large notebooks?|“Small or large” đưa ra hai cỡ để chọn.
Tôi muốn hai quyển vở lớn.|I'd like two large notebooks.|“Large” đứng trước “notebooks”; “I'd like” lịch sự.
Bạn cần bao nhiêu chai nước?|How many bottles of water do you need?|“Bottles of” đếm nước theo chai.
Tôi chỉ cần một chai.|I only need one bottle.|“Only” giới hạn số lượng; “one bottle” là một chai.
Bạn muốn nước lạnh hay nước thường?|Would you like cold water or room-temperature water?|“Or” nêu hai lựa chọn; “room-temperature” là nước ở nhiệt độ phòng.
Tôi chọn nước lạnh.|I'll take the cold water.|“I'll take” là chọn mua; “the cold water” chỉ lựa chọn đã nêu.
Bạn cần mấy chiếc bút?|How many pens do you need?|“How many” hỏi số bút đếm được.
Tôi cần bốn chiếc bút xanh.|I need four blue pens.|“Four” đi với “pens” số nhiều; “blue” đứng trước danh từ.
Bạn muốn loại bút này hay loại kia?|Do you want this pen or that one?|“That one” thay cho chiếc bút kia để tránh lặp.
Tôi thích loại này hơn.|I prefer this one.|“Prefer” nghĩa là thích hơn; “one” thay cho bút.
Chúng ta có đủ tiền mua tất cả không?|Do we have enough money to buy everything?|“Enough money” là đủ tiền; “everything” là mọi thứ.
Có, tổng cộng là mười đô la.|Yes, the total is ten dollars.|“The total” là tổng tiền của các món.
Hãy kiểm tra lại số lượng trước khi trả.|Check the quantities before paying.|“Before paying” chỉ việc kiểm tra trước lúc thanh toán.
Chúng ta có ba quả táo, hai quyển vở và bốn chiếc bút.|We have three apples, two notebooks, and four pens.|“And” nối nhóm cuối của danh sách số lượng.
''',
    "a1-18-14": '''
Hãy viết câu hỏi xem cửa hàng có bút đỏ không.|Write a question asking if the store has red pens.|“If the store has” hỏi có hàng hay không.
Bạn có bút màu đỏ không?|Do you have red pens?|“Do you have” hỏi người bán có món hàng.
Có, chúng tôi còn bút đỏ.|Yes, we have red pens in stock.|“In stock” nghĩa là còn hàng.
Hãy hỏi về vở cỡ lớn.|Ask about large notebooks.|“Ask about” là hỏi về; “large” chỉ cỡ vở.
Bạn có vở cỡ lớn không?|Do you have large notebooks?|“Do you have” hỏi có sẵn loại vở được nêu.
Xin lỗi, loại đó hết hàng.|Sorry, they're out of stock.|“Out of stock” là hết hàng; “they” thay cho vở.
Hãy viết câu hỏi về ngày có hàng lại.|Write a question about when they'll be back in stock.|“Back in stock” nghĩa là có hàng trở lại.
Khi nào cửa hàng có lại loại vở đó?|When will you have those notebooks again?|“When” hỏi thời điểm; “again” là có lại.
Chúng tôi sẽ có vào thứ Hai.|We'll have them on Monday.|“On Monday” chỉ ngày; “them” thay cho vở.
Hãy viết lời nói khi đến quầy thu ngân.|Write what to say at the checkout counter.|“Checkout counter” là quầy thu ngân; “what to say” là lời cần nói.
Tôi muốn trả tiền cho những món này.|I'd like to pay for these items.|“Pay for” là trả tiền cho; “I'd like” lịch sự.
Tổng cộng là bao nhiêu?|How much is the total?|“How much” hỏi số tiền; “the total” là tổng cộng.
Tổng cộng là mười lăm đô la.|The total is fifteen dollars.|“Is” nối tổng tiền với số tiền.
Tôi sẽ trả bằng thẻ.|I'll pay by card.|“Pay by card” là trả bằng thẻ.
Bạn có cần hóa đơn không?|Do you need a receipt?|“Receipt” là hóa đơn; “do you need” hỏi nhu cầu.
Có, cho tôi hóa đơn nhé.|Yes, a receipt, please.|“Please” làm lời yêu cầu lịch sự.
Hãy kiểm tra tiền thối lại.|Check your change.|“Change” là tiền thối lại; “check” là kiểm tra.
Tôi đã nhận đủ tiền thối lại.|I have the right change.|“The right change” nghĩa là số tiền thối lại chính xác.
Hãy cảm ơn người bán.|Thank the shop assistant.|“Thank” là động từ cảm ơn; “shop assistant” là nhân viên bán hàng.
Cảm ơn bạn, chúc một ngày tốt lành.|Thank you. Have a nice day.|“Have a nice day” là lời chúc khi kết thúc giao dịch.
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
