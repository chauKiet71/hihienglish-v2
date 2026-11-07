import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-03-06": '''
Bây giờ là mấy giờ?|What time is it?|“What time” hỏi giờ; “it” là chủ ngữ trong câu hỏi về thời gian.
Bạn có biết bây giờ là mấy giờ không?|Do you know what time it is?|Trong mệnh đề gián tiếp “what time it is”, “it” đứng trước “is”.
Bạn có đồng hồ không?|Do you have a watch?|Câu hỏi hiện tại đơn với “you” dùng “do”; “a watch” là một chiếc đồng hồ đeo tay.
Bạn có thể cho tôi biết giờ không?|Can you tell me the time?|Sau “can” dùng động từ nguyên mẫu “tell”; “the time” chỉ giờ hiện tại.
Xin lỗi, bây giờ là mấy giờ?|Excuse me, what time is it?|“Excuse me” mở đầu câu hỏi lịch sự với người lạ.
Lớp học bắt đầu lúc mấy giờ?|What time does the class start?|Chủ ngữ số ít “the class” làm câu hỏi hiện tại đơn dùng “does”.
Xe buýt đến lúc mấy giờ?|What time does the bus arrive?|Sau trợ động từ “does”, “arrive” giữ dạng nguyên mẫu.
Chúng ta gặp nhau lúc mấy giờ?|What time do we meet?|Chủ ngữ “we” đi với trợ động từ “do” trong câu hỏi.
Bạn thường thức dậy lúc mấy giờ?|What time do you usually wake up?|“Usually” diễn tả thói quen; “do” tạo câu hỏi với “you”.
Bạn đi ngủ lúc mấy giờ?|What time do you go to bed?|“Go to bed” là cụm cố định nghĩa là đi ngủ.
Giờ ăn trưa là lúc mấy giờ?|What time is lunch?|“Lunch” là bữa trưa; câu hỏi với “be” đặt “is” trước chủ ngữ.
Phim bắt đầu lúc mấy giờ?|What time does the film start?|“The film” số ít nên câu hỏi hiện tại đơn dùng “does”.
Cửa hàng mở cửa lúc mấy giờ?|What time does the shop open?|Sau “does” dùng động từ nguyên mẫu “open”.
Cửa hàng đóng cửa lúc mấy giờ?|What time does the shop close?|“Close” là động từ đóng cửa; câu hỏi dùng “does” với “the shop”.
Bạn có rảnh lúc bảy giờ không?|Are you free at seven o'clock?|Giới từ “at” dùng trước một giờ cụ thể.
Chúng ta có thể gặp lúc tám giờ không?|Can we meet at eight o'clock?|Sau “can” dùng động từ nguyên mẫu “meet”; “at” đứng trước giờ.
Bây giờ đã chín giờ chưa?|Is it nine o'clock yet?|“Yet” hỏi liệu đã đến mốc chín giờ hay chưa.
Chúng ta đến muộn rồi phải không?|Are we late?|“Late” là tính từ sau “are”; câu hỏi với “we” bắt đầu bằng “are”.
Bạn có thể kiểm tra giờ không?|Can you check the time?|“Check the time” nghĩa là xem giờ; sau “can” dùng “check”.
Đồng hồ này chỉ mấy giờ?|What time does this clock show?|“This clock” số ít nên câu hỏi dùng “does”; “show” chỉ giờ hiện trên đồng hồ.
''',
    "a1-03-07": '''
Bây giờ là một giờ.|It's one o'clock.|“It's” là “it is”; “o'clock” dùng khi giờ tròn.
Bây giờ là hai giờ.|It's two o'clock.|Số giờ đứng trước “o'clock”; “it's” là chủ ngữ và động từ.
Bây giờ là ba giờ rưỡi.|It's half past three.|“Half past three” nghĩa là ba giờ ba mươi phút.
Bây giờ là bốn giờ mười lăm.|It's a quarter past four.|“A quarter past” nghĩa là mười lăm phút sau giờ được nêu.
Bây giờ là năm giờ bốn mươi lăm.|It's a quarter to six.|“A quarter to six” nghĩa là còn mười lăm phút nữa đến sáu giờ.
Bây giờ là sáu giờ mười phút.|It's ten past six.|“Ten past six” nghĩa là mười phút sau sáu giờ.
Bây giờ là bảy giờ hai mươi phút.|It's twenty past seven.|“Twenty past seven” diễn tả bảy giờ hai mươi phút.
Bây giờ là tám giờ bốn mươi phút.|It's twenty to nine.|“Twenty to nine” nghĩa là còn hai mươi phút đến chín giờ.
Bây giờ là chín giờ năm phút.|It's five past nine.|“Five past nine” nghĩa là năm phút sau chín giờ.
Bây giờ là mười giờ năm mươi lăm.|It's five to eleven.|“Five to eleven” nghĩa là còn năm phút đến mười một giờ.
Lớp bắt đầu lúc tám giờ.|The class starts at eight o'clock.|Giới từ “at” dùng trước giờ cụ thể; “the class” số ít nên “start” thêm “s”.
Tôi ăn sáng lúc bảy giờ rưỡi.|I have breakfast at half past seven.|“At” dùng với thời điểm; “half past seven” là bảy giờ ba mươi.
Xe buýt đến lúc sáu giờ mười lăm.|The bus arrives at a quarter past six.|“Arrives” đi với chủ ngữ số ít “the bus”; “a quarter past” là mười lăm phút sau.
Chúng ta gặp nhau lúc bốn giờ bốn mươi lăm.|We meet at a quarter to five.|“A quarter to five” nghĩa là bốn giờ bốn mươi lăm.
Tôi đi ngủ lúc mười giờ tối.|I go to bed at ten p.m.|“P.m.” chỉ thời gian sau buổi trưa; “at” đứng trước giờ.
Tôi thức dậy lúc sáu giờ sáng.|I wake up at six a.m.|“A.m.” chỉ thời gian trước buổi trưa; “wake up” là thức dậy.
Bây giờ đúng mười hai giờ trưa.|It's exactly noon.|“Noon” là mười hai giờ trưa; “exactly” nhấn mạnh đúng thời điểm.
Bây giờ là nửa đêm.|It's midnight.|“Midnight” là mười hai giờ đêm; không dùng “o'clock” sau từ này.
Tôi đến lúc tám giờ năm phút.|I arrive at five past eight.|“Five past eight” là tám giờ năm phút; “at” nêu giờ đến.
Tàu rời ga lúc chín giờ ba mươi.|The train leaves at half past nine.|“The train” số ít nên “leave” thêm “s”; “half past nine” là chín giờ rưỡi.
''',
    "a1-03-08": '''
Cuộc hẹn của tôi là vào thứ Hai.|My appointment is on Monday.|“On” dùng trước ngày trong tuần; “appointment” là cuộc hẹn.
Cuộc hẹn bắt đầu lúc chín giờ.|The appointment starts at nine o'clock.|“At” dùng trước giờ; “appointment” số ít nên “start” thêm “s”.
Tôi có lịch hẹn vào ngày 5 tháng 6.|I have an appointment on 5 June.|“On” đứng trước ngày cụ thể; “an” dùng trước âm nguyên âm đầu của “appointment”.
Tên trên phiếu hẹn là An.|The name on the appointment card is An.|“On the appointment card” chỉ tên được ghi trên phiếu hẹn; “name” số ít dùng “is”.
Địa điểm là phòng số hai.|The place is room two.|“Room two” là phòng số hai; “the place” số ít đi với “is”.
Giờ hẹn là mười giờ rưỡi.|The appointment time is half past ten.|“Half past ten” nghĩa là mười giờ ba mươi; “time” số ít dùng “is”.
Xin hãy đến sớm mười phút.|Please arrive ten minutes early.|“Ten minutes early” nghĩa là sớm hơn giờ hẹn mười phút.
Tôi cần mang theo giấy tờ tùy thân.|I need to bring my ID.|“Need to + động từ nguyên mẫu” diễn tả việc cần làm; “ID” là giấy tờ tùy thân.
Lịch ghi thứ Ba, không phải thứ Tư.|The calendar says Tuesday, not Wednesday.|“The calendar says” nghĩa là lịch ghi; tên các thứ viết hoa.
Ngày trên lịch là ngày 12 tháng 8.|The date on the calendar is 12 August.|“On the calendar” chỉ nơi ghi thông tin; “date” số ít dùng “is”.
Tôi có hai cuộc hẹn hôm nay.|I have two appointments today.|Sau số “two”, danh từ “appointment” dùng số nhiều.
Cuộc hẹn đầu tiên là lúc tám giờ.|The first appointment is at eight o'clock.|“First” là số thứ tự; “at” dùng trước giờ cụ thể.
Cuộc hẹn thứ hai là lúc ba giờ chiều.|The second appointment is at three p.m.|“Second” là số thứ tự; “p.m.” chỉ buổi chiều.
Giữa hai cuộc hẹn có một giờ nghỉ.|There is a one-hour break between the appointments.|“One-hour” là tính từ ghép đứng trước “break”; “between” chỉ khoảng giữa.
Tôi sẽ ghi giờ hẹn vào điện thoại.|I'll put the appointment time on my phone.|“I'll” là “I will”; “put ... on my phone” nghĩa là lưu thông tin vào điện thoại.
Xin hãy kiểm tra lại ngày hẹn.|Please check the appointment date again.|“Again” yêu cầu kiểm tra thêm lần nữa; “please” làm câu lịch sự.
Tôi đọc được thứ Sáu trên lịch.|I can see Friday on the calendar.|Sau “can” dùng động từ nguyên mẫu “see”; “on the calendar” chỉ nơi hiển thị.
Lịch hẹn đã đổi sang thứ Sáu.|The appointment has moved to Friday.|“Has moved to” nói cuộc hẹn đã chuyển sang ngày mới.
Cuộc hẹn của chúng ta vẫn là lúc hai giờ.|Our appointment is still at two o'clock.|“Still” diễn tả giờ chưa thay đổi; “at” dùng với thời điểm.
Tôi đã xác nhận lịch hẹn rồi.|I have confirmed the appointment.|Hiện tại hoàn thành “have confirmed” nhấn mạnh việc xác nhận đã xong.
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
