import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-07-15": '''
Hôm qua một du khách hỏi tôi đường đến bảo tàng.|Yesterday a visitor asked me how to get to the museum.|“Asked me how to” là hỏi tôi cách đi; “visitor” là du khách.
Tôi giải thích rằng anh ấy cần đi xe buýt số bốn.|I explained that he needed to take bus number four.|“Explained that” dẫn lời giải thích; “needed to take” là cần đi.
Trạm xe ở đối diện cửa hàng sách.|The bus stop was opposite the bookshop.|“Opposite” là đối diện; “was” kể vị trí trong câu chuyện.
Tôi bảo anh ấy lên xe ở trạm đó.|I told him to get on at that stop.|“Told him to” là bảo anh ấy làm gì; “get on” là lên xe.
Anh ấy cần đi qua ba trạm rồi xuống.|He needed to ride for three stops and then get off.|“For three stops” là ba chặng trạm; “then” chỉ thứ tự.
Trạm cần xuống tên là Công viên Trung tâm.|The stop was called Central Park.|“Was called” nghĩa là có tên là.
Từ công viên, bảo tàng cách hai phút đi bộ.|From the park, the museum was a two-minute walk away.|“Two-minute walk away” nêu khoảng đi bộ.
Du khách nhắc lại lộ trình để kiểm tra.|The visitor repeated the route to check.|“Repeated” là nhắc lại; “to check” nêu mục đích.
Tôi xác nhận rằng anh ấy đã hiểu đúng.|I confirmed that he had it right.|“Had it right” nghĩa là hiểu đúng; “confirmed” là xác nhận.
Tình cờ tôi cũng đi cùng tuyến xe đó.|I happened to be taking the same bus.|“Happened to” diễn tả sự tình cờ; “same bus” là cùng chuyến.
Chúng tôi đợi xe cùng nhau ở trạm.|We waited for the bus together at the stop.|“Waited for” là đã đợi; “together” là cùng nhau.
Xe đến muộn năm phút.|The bus arrived five minutes late.|“Five minutes late” nêu mức độ trễ.
Trên xe, tôi chỉ cho anh ấy bảng tên các trạm.|On the bus, I showed him the stop display.|“Showed him” là chỉ cho anh ấy; “stop display” là bảng tên trạm.
Khi xe đến Công viên Trung tâm, tôi nhắc anh ấy xuống.|When we reached Central Park, I reminded him to get off.|“Reminded him to” là nhắc anh ấy làm gì.
Anh ấy cảm ơn và chào tôi.|He thanked me and said goodbye.|“Thanked” là đã cảm ơn; “said goodbye” là chào tạm biệt.
Tôi đi tiếp hai trạm để đến thư viện.|I stayed on for two more stops to reach the library.|“Stayed on” là tiếp tục ở trên xe; “to reach” nêu mục đích.
Tôi xuống xe trước cửa thư viện.|I got off in front of the library.|“Got off” là xuống xe; “in front of” là phía trước.
Tôi đã trả sách đúng hạn hôm đó.|I returned my books on time that day.|“Returned” là đã trả lại; “on time” là đúng hạn.
Đó là một chuyến đi dễ dàng, và tôi vui vì đã giúp được người khác.|It was an easy trip, and I was glad I could help someone.|“Easy trip” là chuyến đi thuận lợi; “glad” là vui.
Tối đó tôi kể chuyện này cho gia đình.|That evening, I told my family about it.|“Told ... about” là kể cho ai nghe về việc đó.
''',
    "a2-08-01": '''
Tôi muốn tìm một phòng cho hai người.|I'm looking for a room for two people.|“Looking for” là đang tìm; “for two people” chỉ số khách.
Khách sạn có phòng hai giường đơn không?|Do you have a room with two single beds?|“With” mô tả phòng có gì; “single beds” là giường đơn.
Có, chúng tôi còn một phòng loại đó.|Yes, we have one room like that available.|“Available” nghĩa là còn phòng để đặt.
Tôi muốn một giường lớn thay vì hai giường nhỏ.|I'd prefer one large bed instead of two small ones.|“Instead of” là thay vì; “ones” thay cho giường.
Vậy bạn cần phòng giường đôi.|Then you need a room with a double bed.|“Double bed” là giường đôi; “then” rút kết luận.
Phòng giường đôi có cửa sổ không?|Does the double room have a window?|“Does ... have” hỏi đặc điểm của phòng.
Có, cửa sổ nhìn ra sân trong.|Yes, its window faces the courtyard.|“Faces” nghĩa là hướng ra; “courtyard” là sân trong.
Chúng tôi đi cùng một em bé.|We're traveling with a baby.|“Traveling with” là đi cùng; “baby” là em bé.
Khách sạn có thể đặt thêm nôi không?|Can the hotel add a baby cot?|“Can” hỏi khả năng; “baby cot” là nôi em bé.
Có, hãy báo trước khi nhận phòng.|Yes, please tell us before check-in.|“Before check-in” là trước lúc nhận phòng.
Tôi cần một phòng yên tĩnh để ngủ.|I need a quiet room to sleep in.|“To sleep in” nêu mục đích cần phòng.
Phòng phía sau thường yên tĩnh hơn.|The rooms at the back are usually quieter.|“Quieter” là yên tĩnh hơn; “usually” chỉ thường lệ.
Tôi có thể chọn phòng ở tầng trệt không?|Can I choose a room on the ground floor?|“Ground floor” là tầng trệt; “on” đi với tầng.
Hiện còn một phòng ở tầng trệt.|There is one room left on the ground floor.|“One room left” nghĩa là còn một phòng.
Phòng đó có phòng tắm riêng chứ?|Does that room have a private bathroom?|“Private bathroom” là phòng tắm riêng.
Có, mọi phòng ở đây đều có phòng tắm riêng.|Yes, every room here has its own bathroom.|“Every room” đi với “has”; “its own” là riêng của nó.
Tôi muốn phòng gần thang máy.|I'd like a room near the lift.|“Near” chỉ vị trí; “lift” là thang máy.
Phòng gần thang máy có thể hơi ồn.|A room near the lift may be a little noisy.|“May be” chỉ khả năng; “a little noisy” là hơi ồn.
Vậy tôi chọn phòng yên tĩnh ở phía sau.|Then I'll choose a quiet room at the back.|“I'll choose” chốt lựa chọn; “at the back” là phía sau.
Bạn có thể cho tôi xem ảnh phòng không?|Could you show me a photo of the room?|“Could you” nhờ lịch sự; “a photo of” là ảnh của.
''',
    "a2-08-02": '''
Một đêm ở phòng đôi giá bao nhiêu?|How much is a double room per night?|“How much” hỏi giá; “per night” là mỗi đêm.
Phòng đôi giá sáu trăm nghìn đồng một đêm.|A double room costs six hundred thousand dong per night.|“Costs” nêu giá; “per night” chỉ đơn vị tính.
Giá đó đã bao gồm bữa sáng chưa?|Does that price include breakfast?|Sau “does” dùng “include”; “breakfast” là bữa sáng.
Có, bữa sáng đã nằm trong giá phòng.|Yes, breakfast is included in the room price.|“Is included” nghĩa là đã bao gồm.
Phòng hai giường đơn có giá như vậy không?|Does a twin room cost the same?|“Twin room” là phòng hai giường đơn; “the same” là bằng nhau.
Phòng hai giường đơn rẻ hơn năm mươi nghìn đồng.|A twin room is fifty thousand dong cheaper.|“Cheaper” so sánh giá thấp hơn.
Vậy giá phòng hai giường đơn là năm trăm năm mươi nghìn đồng.|So a twin room costs five hundred and fifty thousand dong.|“So” nêu phép tính; 600 nghìn trừ 50 nghìn.
Tôi định ở hai đêm.|I plan to stay for two nights.|“Plan to” nói dự định; “for two nights” là hai đêm.
Hai đêm phòng đôi sẽ là một triệu hai trăm nghìn đồng.|Two nights in a double room will cost one million two hundred thousand dong.|“Will cost” dự tính tổng giá cho hai đêm.
Tôi có phải trả thêm thuế không?|Do I have to pay extra tax?|“Have to” hỏi nghĩa vụ; “extra tax” là thuế thêm.
Giá trên đã gồm tất cả các khoản phí.|The price shown includes all fees.|“Includes” đi với “price” số ít; “all fees” là mọi khoản phí.
Tôi muốn biết giá phòng cho ba người.|I'd like to know the price of a room for three.|“I'd like to know” là muốn biết lịch sự.
Phòng ba người là tám trăm nghìn đồng một đêm.|A room for three costs eight hundred thousand dong per night.|“Room for three” là phòng ba người; “per night” là mỗi đêm.
Có giảm giá nếu ở ba đêm không?|Is there a discount for a three-night stay?|“Three-night stay” là kỳ ở ba đêm; “discount” là giảm giá.
Hãy xem mức giá cuối cùng trước khi đặt.|Please check the final price before booking.|“Final price” là giá cuối; “before booking” là trước khi đặt.
Tôi có thể thanh toán khi nhận phòng không?|Can I pay when I check in?|“Check in” là nhận phòng; “when” chỉ thời điểm.
Có, bạn có thể trả tại quầy lễ tân.|Yes, you can pay at the front desk.|“Front desk” là quầy lễ tân; “at” chỉ nơi.
Khách sạn chấp nhận tiền mặt hay thẻ?|Does the hotel accept cash or cards?|“Accept” là chấp nhận; “or” nêu hai cách trả.
Chúng tôi chấp nhận cả hai.|We accept both.|“Both” nghĩa là cả hai cách thanh toán.
Cảm ơn, tôi sẽ chọn phòng phù hợp ngân sách.|Thanks, I'll choose a room that fits my budget.|“Fits my budget” là phù hợp ngân sách.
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
    path = Path(__file__).resolve().parents[1] / "content" / "lessons" / lessons[lesson_id]["level"].lower() / f"{lesson_id}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(lesson_id, len(rows))
