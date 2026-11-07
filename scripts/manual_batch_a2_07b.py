import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-07-03": '''
Xin lỗi, vé xe buýt đến trung tâm giá bao nhiêu?|Excuse me, how much is a bus ticket to the center?|“How much” hỏi giá; “to the center” chỉ điểm đến.
Vé một lượt là mười lăm nghìn đồng.|A one-way ticket is fifteen thousand dong.|“One-way ticket” là vé một lượt; “is” nối với giá.
Học sinh có được giảm giá không?|Is there a student discount?|“Is there” hỏi có hay không; “discount” là giảm giá.
Có, vé học sinh chỉ mười nghìn đồng.|Yes, a student ticket is only ten thousand dong.|“Only” nhấn mạnh giá ưu đãi.
Tôi cần xuất trình thẻ học sinh chứ?|Do I need to show my student card?|“Need to” hỏi có bắt buộc; “show” là xuất trình.
Có, hãy đưa thẻ khi mua vé.|Yes, please show it when you buy the ticket.|“When” chỉ lúc mua vé; “it” thay cho thẻ.
Vé khứ hồi thông thường có rẻ hơn hai vé lẻ không?|Is a standard return ticket cheaper than two single tickets?|“Cheaper than” so sánh giá; “standard” là vé thông thường.
Vé khứ hồi giá hai mươi lăm nghìn đồng.|A return ticket costs twenty-five thousand dong.|“Costs” dùng để nêu giá của một vé.
Như vậy tôi tiết kiệm được năm nghìn đồng.|That saves me five thousand dong.|“Saves me” nghĩa là giúp tôi tiết kiệm.
Vé tàu đến ga kế tiếp giá bao nhiêu?|How much is the train ticket to the next station?|“How much” hỏi giá; “next station” là ga kế tiếp.
Vé tàu là bốn mươi nghìn đồng.|The train ticket is forty thousand dong.|“Is” nối tên vé với mức giá.
Giá đó đã bao gồm chỗ ngồi chưa?|Does that price include a seat?|Sau “does” dùng “include” nguyên mẫu; “seat” là ghế.
Có, bạn sẽ có một chỗ ngồi.|Yes, you'll have a seat.|“You'll have” nghĩa là sẽ có; “seat” là chỗ ngồi.
Trẻ em dưới sáu tuổi có phải mua vé không?|Do children under six need a ticket?|“Under six” nghĩa là dưới sáu tuổi; “need” là cần.
Theo bảng giá này, trẻ dưới sáu tuổi không cần vé.|According to this fare list, children under six don't need a ticket.|“According to” nêu nguồn; “under six” là dưới sáu tuổi.
Tôi có thể xem bảng giá ở đâu?|Where can I see the fare list?|“Where” hỏi nơi; “fare list” là bảng giá vé.
Bảng giá nằm cạnh quầy vé.|The fare list is next to the ticket counter.|“Next to” là cạnh; “ticket counter” là quầy vé.
Giá vé có thay đổi vào cuối tuần không?|Do fares change on weekends?|“Do ... change” hỏi giá có đổi; “on weekends” là cuối tuần.
Theo bảng này, giá cuối tuần vẫn như ngày thường.|According to this list, weekend fares are the same.|“According to” nêu nguồn; “the same” là không đổi.
Cảm ơn, giờ tôi biết cần chuẩn bị bao nhiêu tiền.|Thanks, now I know how much money to bring.|“How much money to bring” là cần mang bao nhiêu tiền.
''',
    "a2-07-04": '''
Xin chào, tôi muốn mua hai vé xe buýt.|Hello, I'd like to buy two bus tickets.|“I'd like to” là yêu cầu lịch sự; “two tickets” là hai vé.
Bạn muốn đi đến trạm nào?|Which stop are you going to?|“Which stop” hỏi trạm đích cụ thể.
Chúng tôi muốn xuống ở trạm Bảo tàng Thành phố.|We want to get off at the City Museum stop.|“Get off at” là xuống xe ở một trạm; đây là tên trạm.
Vé một lượt hay vé khứ hồi?|One-way or return tickets?|Hai loại vé được nối bằng “or” để hỏi lựa chọn.
Cho tôi hai vé khứ hồi.|Two return tickets, please.|“Please” làm yêu cầu lịch sự; “return tickets” là vé khứ hồi.
Mỗi vé giá hai mươi lăm nghìn đồng.|Each ticket costs twenty-five thousand dong.|“Each ticket” là mỗi vé, dùng động từ số ít “costs”.
Vậy tổng cộng là năm mươi nghìn đồng.|That's fifty thousand dong in total.|“In total” nghĩa là tổng cộng; hai vé nhân giá mỗi vé.
Tôi có thể trả bằng thẻ không?|Can I pay by card?|“Pay by card” là thanh toán bằng thẻ.
Được, hãy đặt thẻ lên máy này.|Yes, tap your card on this machine.|“Tap your card” là chạm thẻ; “on this machine” chỉ máy.
Tôi cũng có thể trả tiền mặt chứ?|Can I pay cash instead?|“Instead” nghĩa là thay vào đó; “pay cash” là trả tiền mặt.
Có, cả hai cách đều được.|Yes, either way is fine.|“Either way” nghĩa là cách nào trong hai cách cũng được.
Tôi sẽ trả tiền mặt.|I'll pay in cash.|“Pay in cash” là trả bằng tiền mặt.
Đây là một trăm nghìn đồng.|Here's one hundred thousand dong.|“Here's” dùng khi đưa tiền cho người khác.
Tiền thối lại của bạn là năm mươi nghìn đồng.|Your change is fifty thousand dong.|“Change” trong mua bán là tiền thối lại.
Đây là hai tấm vé của bạn.|Here are your two tickets.|“Here are” dùng với hai tấm vé số nhiều.
Tôi cần giữ vé đến lúc về phải không?|Do I need to keep the tickets for the return trip?|“Keep the tickets” là giữ vé; “return trip” là chuyến về.
Đúng, hãy đưa vé khi lên xe chiều nay.|Yes, show them when you get on this afternoon.|“Them” thay cho hai vé; “get on” là lên xe.
Xe khởi hành ở cửa số ba.|The bus leaves from gate number three.|“Leaves from” là khởi hành từ; “gate” là cửa lên xe.
Tôi sẽ kiểm tra số cửa trên vé.|I'll check the gate number on the tickets.|“Gate number” là số cửa; “on the tickets” chỉ nơi ghi.
Cảm ơn bạn, tôi đã mua xong vé.|Thank you, I've got my tickets now.|“I've got” nghĩa là đã có vé; “now” là lúc này.
''',
    "a2-07-05": '''
Chuyến tàu tiếp theo khởi hành lúc mấy giờ?|What time does the next train leave?|“What time” hỏi giờ; “does ... leave” hỏi lịch khởi hành.
Chuyến tiếp theo rời ga lúc chín giờ hai mươi.|The next train leaves at nine twenty.|“Leaves” diễn tả lịch cố định; “at” chỉ giờ.
Hiện giờ là mấy giờ?|What time is it now?|“Now” hỏi giờ hiện tại.
Mới chín giờ kém mười thôi.|It's only ten to nine.|“Ten to nine” là chín giờ kém mười; “only” là mới.
Vậy tôi còn ba mươi phút.|So I have thirty minutes left.|“So” nêu kết quả; “left” ở đây là còn lại.
Tàu có khởi hành đúng giờ không?|Does the train usually leave on time?|“On time” là đúng giờ; “usually” hỏi thói quen.
Theo bảng điện tử, chuyến này chưa bị chậm.|According to the display, this train isn't delayed.|“According to” nêu nguồn; “delayed” là bị chậm.
Xe buýt đến sân bay chạy lúc mấy giờ?|When does the airport bus depart?|“When” hỏi giờ; “depart” là khởi hành.
Nó chạy lúc sáu giờ và sáu giờ ba mươi.|It leaves at six and six thirty.|“Leaves at” nêu hai giờ khởi hành.
Chuyến sáu giờ còn kịp không?|Can I still catch the six o'clock bus?|“Catch the bus” nghĩa là kịp chuyến xe.
Không, xe vừa rời bến.|No, it just left.|“Just left” là vừa rời đi.
Vậy tôi sẽ đợi chuyến sáu giờ ba mươi.|Then I'll wait for the six thirty bus.|“Wait for” là đợi; “then” nêu lựa chọn tiếp.
Chuyến xe cuối cùng khởi hành lúc nào?|When does the last bus leave?|“Last bus” là chuyến cuối; “leave” là khởi hành.
Chuyến cuối rời bến lúc mười giờ tối.|The last bus leaves at ten at night.|“At ten at night” là lúc mười giờ tối.
Tôi nên có mặt trước giờ đi bao lâu?|How early should I arrive before departure?|“How early” hỏi cần đến sớm bao lâu.
Hãy đến trước ít nhất mười phút.|Arrive at least ten minutes early.|“At least” nghĩa là ít nhất; “early” là sớm.
Tôi sẽ đặt báo thức để không lỡ chuyến.|I'll set an alarm so I don't miss the bus.|“So” nêu mục đích; “miss the bus” là lỡ xe.
Giờ khởi hành có ghi trên vé không?|Is the departure time printed on the ticket?|“Is ... printed” là được in; “departure time” là giờ đi.
Có, nó ở góc trên bên phải.|Yes, it's in the top right corner.|“Top right corner” là góc trên bên phải.
Tôi sẽ kiểm tra lại bảng giờ trước khi lên xe.|I'll check the timetable again before boarding.|“Timetable” là bảng giờ; “before boarding” là trước khi lên xe.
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
