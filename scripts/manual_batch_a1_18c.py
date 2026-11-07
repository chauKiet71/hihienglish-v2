import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-18-06": '''
Bạn muốn chiếc áo đỏ hay áo xanh?|Do you want the red shirt or the blue shirt?|“Or” đưa ra hai lựa chọn; màu đứng trước danh từ.
Tôi chọn chiếc áo xanh.|I'll take the blue shirt.|“I'll take” dùng khi quyết định mua.
Vì sao bạn chọn nó?|Why do you choose it?|“Why” hỏi lý do; “it” thay cho chiếc áo.
Vì màu xanh hợp với tôi.|Because blue suits me.|“Because” nêu lý do; “suits me” là hợp với tôi.
Bạn thích chiếc mũ nhỏ hay mũ lớn?|Do you prefer the small hat or the large one?|“One” thay cho “hat” để tránh lặp; “or” nêu lựa chọn.
Tôi thích chiếc mũ lớn hơn.|I prefer the larger hat.|“Larger” là lớn hơn; “prefer” là thích hơn.
Chiếc mũ lớn giá bao nhiêu?|How much is the larger hat?|“How much” hỏi giá; “larger” xác định chiếc mũ.
Nó giá mười đô la.|It's ten dollars.|“It's” thay cho mũ; giá tiền đứng sau “is”.
Chiếc mũ nhỏ giá tám đô la.|The small hat is eight dollars.|“Is + giá tiền” nói giá món hàng.
Tôi chỉ có chín đô la.|I only have nine dollars.|“Only” nhấn mạnh giới hạn số tiền.
Vậy tôi sẽ lấy chiếc mũ nhỏ.|Then I'll take the small hat.|“Then” nêu quyết định từ thông tin trước; “I'll take” là chọn mua.
Bạn muốn táo hay chuối?|Would you like apples or bananas?|“Would you like” hỏi ý muốn lịch sự; “or” nêu hai loại quả.
Tôi muốn hai quả táo.|I'd like two apples.|“Two” đi với “apples” số nhiều.
Quả táo nào trông ngon hơn?|Which apple looks better?|“Which apple” hỏi chọn một quả; “better” là tốt hơn.
Quả bên trái trông tươi hơn.|The one on the left looks fresher.|“The one” thay cho quả táo; “fresher” là tươi hơn.
Tôi sẽ chọn quả bên trái.|I'll choose the one on the left.|“The one” thay cho vật đã biết; “on the left” là bên trái.
Bạn muốn trả bằng thẻ hay tiền mặt?|Would you like to pay by card or in cash?|“By card” và “in cash” là hai cách thanh toán.
Tôi sẽ trả bằng tiền mặt.|I'll pay in cash.|“Pay in cash” nghĩa là trả bằng tiền mặt.
Chọn một món phù hợp với số tiền bạn có.|Choose an item you can afford.|“Can afford” nghĩa là có đủ tiền mua.
Tôi chọn món rẻ hơn.|I choose the cheaper item.|“Cheaper” là rẻ hơn khi so hai món.
''',
    "a1-18-07": '''
Bạn có bút màu xanh không?|Do you have blue pens?|“Do you have” hỏi cửa hàng có hàng; “blue pens” là bút xanh.
Có, chúng tôi còn bút xanh.|Yes, we have blue pens in stock.|“In stock” nghĩa là còn hàng.
Bạn có vở kẻ dòng không?|Do you have lined notebooks?|“Lined notebooks” là vở có dòng kẻ.
Xin lỗi, vở đó hết hàng rồi.|Sorry, those notebooks are out of stock.|“Out of stock” nghĩa là hết hàng; “those notebooks” là số nhiều.
Khi nào cửa hàng có lại?|When will you have them again?|“Will ... again” hỏi thời điểm có lại; “them” thay cho vở.
Chúng tôi sẽ có vào thứ Hai.|We'll have them on Monday.|“On Monday” chỉ ngày; “them” thay cho vở đã hỏi.
Bạn còn áo cỡ vừa không?|Do you still have medium shirts?|“Still have” hỏi còn hàng hay không; “medium” chỉ cỡ.
Chỉ còn một chiếc.|We only have one left.|“One left” nghĩa là còn một chiếc; “only” nhấn mạnh số lượng.
Áo màu trắng còn hàng không?|Is the white shirt in stock?|“In stock” hỏi còn hàng; “white” chỉ màu áo.
Không, chỉ còn màu đen.|No, we only have it in black.|“In black” chỉ phiên bản màu đen; “only” là chỉ.
Bạn có loại màu khác không?|Do you have it in another color?|“In another color” hỏi phiên bản màu khác.
Có, chúng tôi có màu xanh lá.|Yes, we have it in green.|“In green” chỉ món hàng màu xanh lá.
Đôi giày này có cỡ ba mươi tám không?|Do you have these shoes in size thirty-eight?|“In size thirty-eight” hỏi giày có cỡ cần tìm.
Xin lỗi, cỡ đó đã hết.|Sorry, that size is sold out.|“Sold out” nghĩa là đã bán hết.
Bạn có thể kiểm tra kho không?|Can you check the stockroom?|“Can you” là lời nhờ; “stockroom” là kho hàng.
Để tôi kiểm tra ngay.|Let me check right away.|“Let me” là để tôi; “right away” là ngay.
Trong kho còn một đôi.|There's one pair left in the stockroom.|“One pair left” nghĩa là còn một đôi; “in” chỉ trong kho.
Tốt quá, tôi muốn thử đôi đó.|Great, I'd like to try them on.|“Try them on” là đi thử; “them” thay cho đôi giày.
Bạn có giữ hàng cho tôi đến chiều không?|Can you hold it for me until this afternoon?|“Hold it for me” là giữ món hàng cho tôi; “until” chỉ đến thời điểm.
Được, tôi sẽ để riêng món đó.|Yes, I'll set it aside.|“Set it aside” nghĩa là để riêng món hàng.
''',
    "a1-18-08": '''
Tôi muốn trả tiền cho những món này.|I'd like to pay for these items.|“Pay for” là trả tiền cho; “these items” là những món này.
Quầy thu ngân ở đâu?|Where is the checkout counter?|“Where” hỏi vị trí; “checkout counter” là quầy thu ngân.
Quầy ở gần cửa ra.|The counter is near the exit.|“Near the exit” nghĩa là gần cửa ra.
Xin chào, tôi mua một chiếc áo và một chiếc mũ.|Hello, I'm buying a shirt and a hat.|“Am buying” nói việc mua đang diễn ra; “and” nối hai món.
Bạn có thẻ thành viên không?|Do you have a membership card?|“Membership card” là thẻ thành viên; “do you have” hỏi sở hữu.
Không, tôi chưa có.|No, I don't have one.|“One” thay cho thẻ thành viên để tránh lặp.
Tổng cộng là bao nhiêu?|How much is the total?|“The total” là tổng số tiền cần trả.
Tổng cộng là mười tám đô la.|The total is eighteen dollars.|“Is + số tiền” nêu tổng giá.
Tôi có thể trả bằng thẻ không?|Can I pay by card?|“Can I” hỏi có thể làm gì; “pay by card” là trả bằng thẻ.
Được, vui lòng đưa thẻ vào máy.|Yes, please insert your card.|“Insert your card” là đưa thẻ vào máy; “please” làm lời hướng dẫn lịch sự.
Tôi cần nhập mã PIN không?|Do I need to enter my PIN?|“Need to enter” là cần nhập; “PIN” là mã bảo mật thẻ.
Có, hãy nhập mã của bạn.|Yes, enter your PIN.|“Enter” là nhập; câu mệnh lệnh đưa hướng dẫn.
Giao dịch đã xong.|The payment went through.|“Went through” nghĩa là giao dịch đã được xử lý thành công.
Bạn có muốn nhận hóa đơn không?|Would you like a receipt?|“Would you like” hỏi ý muốn lịch sự; “receipt” là hóa đơn.
Có, cho tôi hóa đơn nhé.|Yes, a receipt, please.|“Please” làm lời yêu cầu lịch sự.
Tôi sẽ trả bằng tiền mặt lần này.|I'll pay in cash this time.|“Pay in cash” là trả bằng tiền mặt; “this time” là lần này.
Đây là hai mươi đô la.|Here's twenty dollars.|“Here's” thường dùng khi đưa một khoản tiền, dù có nhiều tờ.
Tiền thối lại của bạn là hai đô la.|Your change is two dollars.|“Change” là tiền thối lại; “is” nối với số tiền.
Cảm ơn, tôi đã nhận đủ.|Thank you, that's the right change.|“The right change” nghĩa là số tiền thối lại chính xác.
Chúc bạn một ngày tốt lành.|Have a nice day.|Đây là lời chào lịch sự khi kết thúc giao dịch.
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
