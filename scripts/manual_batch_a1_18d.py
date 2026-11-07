import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-18-09": '''
Cảm ơn bạn đã giúp tôi.|Thank you for helping me.|“Thank you for” đi với động từ dạng “-ing”: “helping”.
Không có gì ạ.|You're welcome.|Đây là câu đáp lịch sự khi được cảm ơn.
Cảm ơn bạn đã tìm đúng cỡ áo.|Thanks for finding the right size.|“Thanks for finding” là cảm ơn vì đã tìm; “right size” là cỡ phù hợp.
Rất vui được giúp bạn.|I'm happy to help.|“Happy to help” diễn tả sẵn lòng giúp đỡ.
Cảm ơn bạn đã cho tôi thử chiếc áo.|Thank you for letting me try on the shirt.|“Letting me try on” là cho tôi mặc thử.
Chiếc áo rất vừa.|The shirt fits very well.|“Fits” đi với “the shirt” số ít; “very well” là rất vừa.
Cảm ơn bạn đã giải thích giá.|Thanks for explaining the price.|Sau “for” dùng “explaining” dạng “-ing”.
Tôi hiểu giá giảm rồi.|I understand the sale price now.|“Sale price” là giá sau giảm; “now” là bây giờ.
Cảm ơn vì đã kiểm tra kho.|Thank you for checking the stockroom.|“Checking the stockroom” là việc kiểm tra kho.
Bạn đã tìm được đôi giày của tôi.|You found the shoes I wanted.|“I wanted” bổ nghĩa cho đôi giày tôi muốn.
Cảm ơn bạn đã gói món quà.|Thank you for wrapping the gift.|“Wrapping” là gói quà; sau “for” dùng dạng “-ing”.
Giấy gói rất đẹp.|The wrapping paper looks lovely.|“Looks lovely” tả vẻ ngoài của giấy gói.
Cảm ơn bạn đã đưa hóa đơn.|Thanks for giving me the receipt.|“Giving me” là đưa cho tôi; “receipt” là hóa đơn.
Tôi sẽ giữ hóa đơn này.|I'll keep this receipt.|“I'll” nói quyết định; “keep” là giữ lại.
Cảm ơn bạn đã chỉ tôi đến quầy thu ngân.|Thank you for showing me the checkout counter.|“Showing me” nghĩa là chỉ cho tôi thấy.
Chúc bạn một ngày tốt lành.|Have a nice day.|Đây là lời chào lịch sự khi rời cửa hàng.
Cảm ơn, bạn cũng vậy.|Thank you, you too.|“You too” đáp lại lời chúc tương tự.
Tôi rất hài lòng với món hàng.|I'm very happy with my purchase.|“Purchase” là món đã mua; “happy with” là hài lòng với.
Cảm ơn bạn đã phục vụ rất tận tình.|Thank you for being so helpful.|“Being so helpful” khen sự nhiệt tình giúp đỡ.
Hẹn gặp lại lần sau.|See you next time.|“Next time” chỉ lần gặp sau; đây là lời chào thân thiện.
''',
    "a1-18-10": '''
Xin chào, tôi có thể giúp gì cho bạn?|Hello, how can I help you?|“How can I help you?” là lời chào thường dùng của người bán.
Tôi muốn mua một chiếc áo phông.|I'd like to buy a T-shirt.|“I'd like to buy” là cách nói mong muốn lịch sự.
Bạn muốn màu gì?|What color would you like?|“What color” hỏi màu; “would you like” là cách hỏi lịch sự.
Tôi muốn màu xanh dương.|I'd like blue.|Tên màu đứng riêng sau “I'd like” khi đã biết món hàng.
Bạn mặc cỡ nào?|What size do you wear?|“What size” hỏi kích cỡ; “wear” là mặc.
Tôi mặc cỡ vừa.|I wear a medium.|“A medium” là cách nói tắt cho cỡ vừa.
Đây là chiếc áo màu xanh cỡ vừa.|Here's a blue one in medium.|“One” thay cho chiếc áo; “in medium” chỉ cỡ.
Tôi có thể thử nó không?|Can I try it on?|“Try it on” là mặc thử; “it” nằm giữa động từ và “on”.
Phòng thử đồ ở bên phải.|The fitting room is on the right.|“Fitting room” là phòng thử đồ; “on the right” chỉ hướng.
Chiếc áo này vừa với tôi.|This shirt fits me.|“Fits” đi với chủ ngữ số ít; nghĩa là vừa người.
Nó giá bao nhiêu?|How much is it?|“How much” hỏi giá; “it” thay cho áo.
Nó giá mười hai đô la.|It's twelve dollars.|“It's” thay cho chiếc áo; giá tiền theo sau “is”.
Hôm nay có giảm giá không?|Is it on sale today?|“On sale” nghĩa là đang giảm giá.
Có, giá mới là mười đô la.|Yes, the new price is ten dollars.|“New price” là giá mới sau giảm.
Tôi sẽ lấy chiếc áo này.|I'll take this shirt.|“I'll take” dùng khi quyết định mua.
Bạn muốn trả bằng thẻ hay tiền mặt?|Would you like to pay by card or in cash?|“By card” và “in cash” là hai cách thanh toán.
Tôi trả bằng thẻ.|I'll pay by card.|“Pay by card” là trả bằng thẻ; “I'll” nêu quyết định.
Bạn có cần túi không?|Do you need a bag?|“Do you need” hỏi nhu cầu; “a bag” là túi đựng hàng.
Có, cho tôi một chiếc túi nhé.|Yes, a bag, please.|“Please” làm lời yêu cầu lịch sự.
Cảm ơn, chúc bạn một ngày tốt lành.|Thank you. Have a nice day.|“Have a nice day” là lời chúc khi kết thúc giao dịch.
''',
    "a1-18-11": '''
Tôi nghe thấy câu hỏi về giá.|I hear a question about the price.|“About the price” nêu chủ đề câu hỏi được nghe.
Người nói hỏi: “Món này giá bao nhiêu?”|The speaker asks, “How much is this?”|“Asks” dẫn câu hỏi; “how much” hỏi giá.
Tôi nghe thấy giá “hai đô la”.|I hear the price “two dollars”.|“Two dollars” là hai đô la; “price” là giá.
Chiếc bút giá hai đô la.|The pen is two dollars.|“Is + số tiền” nêu giá món hàng.
Tôi nghe thấy giá “năm đô la”.|I hear the price “five dollars”.|“Five dollars” là năm đô la.
Cuốn vở giá năm đô la.|The notebook costs five dollars.|“Costs” đi với chủ ngữ số ít và có nghĩa là có giá.
Người nói nhắc đến mười đô la.|The speaker mentions ten dollars.|“Mentions” là nhắc đến; “ten dollars” là mười đô la.
Chiếc áo giá mười đô la.|The shirt is ten dollars.|“Is + giá tiền” là cách nói giá đơn giản.
Tôi nghe thấy cụm “ba đô la năm mươi xu”.|I hear “three dollars and fifty cents”.|“And fifty cents” là thêm năm mươi xu.
Một chiếc bánh giá ba đô la năm mươi xu.|A cake is three dollars and fifty cents.|“A cake” là một chiếc bánh; “is” nối với giá.
Người nói hỏi giá của chiếc mũ.|The speaker asks the price of the hat.|“The price of” là giá của món đồ.
Chiếc mũ giá bao nhiêu?|How much is the hat?|“How much” đứng đầu câu hỏi về giá.
Tôi nghe thấy câu trả lời “tám đô la”.|I hear the answer “eight dollars”.|“The answer” giới thiệu đáp án được nghe.
Chiếc mũ giá tám đô la.|The hat is eight dollars.|“The hat” chỉ món đã nhắc; “is” nêu giá.
Tôi nghe thấy giá “mười lăm đô la”.|I hear the price “fifteen dollars”.|“Fifteen” là mười lăm; “dollars” số nhiều.
Đôi giày giá mười lăm đô la.|The shoes are fifteen dollars.|“Shoes” số nhiều nên dùng “are”.
Hãy chọn nhãn ghi giá mười lăm đô la.|Choose the tag showing fifteen dollars.|“Showing fifteen dollars” bổ nghĩa cho nhãn giá cần chọn.
Giá trên nhãn màu đỏ thấp hơn.|The price on the red tag is lower.|“Lower” là thấp hơn khi so giá.
Tôi nghe thấy hai giá khác nhau.|I hear two different prices.|“Two prices” số nhiều; “different” là khác nhau.
Hãy viết giá thấp hơn mà bạn nghe thấy.|Write down the lower price you hear.|“Write down” là ghi lại; “lower price” là giá thấp hơn.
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
