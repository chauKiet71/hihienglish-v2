import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-07-06": '''
Tôi cần xuống ở trạm Bệnh viện Trung tâm.|I need to get off at the Central Hospital stop.|“Get off at” nghĩa là xuống xe tại một trạm.
Trạm đó là trạm thứ mấy?|Which stop is that?|“Which stop” hỏi trạm cụ thể trong tuyến.
Đó là trạm thứ năm trên tuyến này.|It's the fifth stop on this route.|“Fifth” là số thứ tự thứ năm; “route” là tuyến.
Tôi có phải đổi xe trước khi đến đó không?|Do I have to change buses before we get there?|“Have to” hỏi sự cần thiết; “change buses” là đổi xe.
Không, xe này đi thẳng đến bệnh viện.|No, this bus goes straight to the hospital.|“Goes straight to” nghĩa là đến thẳng nơi đó.
Xin nhắc tôi khi trạm đó đến gần.|Please let me know when we're near that stop.|“Let me know” là báo cho tôi; “near” là gần.
Tôi sẽ để ý bảng thông báo trên xe.|I'll watch the display on the bus.|“Watch the display” là theo dõi bảng hiển thị.
Trạm tiếp theo là Công viên Hoa.|The next stop is Flower Park.|“Next stop” là trạm ngay sau trạm hiện tại.
Sau Công viên Hoa còn mấy trạm nữa?|How many stops are left after Flower Park?|“How many stops are left” hỏi số trạm còn lại.
Chỉ còn một trạm nữa là đến bệnh viện.|There's just one more stop until the hospital.|“One more stop” là còn một trạm nữa; “until” chỉ điểm đến.
Tôi sẽ chuẩn bị túi trước khi xuống.|I'll get my bag ready before getting off.|“Get ... ready” là chuẩn bị sẵn; “before getting off” chỉ thứ tự.
Tôi cần bấm nút báo dừng không?|Do I need to press the stop button?|“Press the stop button” là bấm nút báo dừng.
Có, hãy bấm trước khi xe đến trạm.|Yes, press it before the bus reaches the stop.|“Before” chỉ thời điểm; “reaches” là đến.
Tôi nghe loa gọi tên Bệnh viện Trung tâm rồi.|I just heard the Central Hospital stop announced.|“Heard ... announced” là nghe tên trạm được thông báo.
Tôi nên xuống cửa trước hay cửa sau?|Should I get off at the front or back door?|“Front or back” đưa ra hai cửa để chọn.
Hãy xuống ở cửa sau của xe.|Use the back door to get off.|“Back door” là cửa sau; “to get off” nêu mục đích.
Từ trạm này đi bộ đến bệnh viện gần không?|Is the hospital close to this stop?|“Close to” nghĩa là gần.
Có, bệnh viện ở ngay bên kia đường.|Yes, the hospital is just across the street.|“Just across the street” là ngay bên kia đường.
Tôi sẽ chờ đèn xanh rồi qua đường.|I'll wait for the green light before crossing.|“Before crossing” chỉ việc chờ trước khi qua đường.
Cảm ơn, tôi đã xuống đúng trạm.|Thanks, I got off at the right stop.|“Got off” là đã xuống xe; “right stop” là đúng trạm.
''',
    "a2-07-07": '''
Tôi vừa lỡ chuyến tàu lúc tám giờ.|I just missed the eight o'clock train.|“Just missed” nghĩa là vừa lỡ; “eight o'clock train” là chuyến tám giờ.
Chuyến tiếp theo khởi hành lúc nào?|When does the next train leave?|“When” hỏi giờ; “next train” là chuyến tiếp.
Chuyến sau đi lúc tám giờ ba mươi.|The next one leaves at eight thirty.|“The next one” thay cho chuyến tàu tiếp theo.
Tôi có cần mua vé mới không?|Do I need to buy a new ticket?|“Need to” hỏi có cần; “new ticket” là vé mới.
Hãy hỏi nhân viên ở quầy vé.|Ask the staff at the ticket counter.|“At the ticket counter” chỉ nơi hỏi; “staff” là nhân viên.
Tôi có thể dùng vé này cho chuyến sau không?|Can I use this ticket for the next train?|“Can I” hỏi có được phép; “for” chỉ chuyến áp dụng.
Nhân viên nói vé của tôi còn dùng được.|The clerk says my ticket is still valid.|“Still valid” nghĩa là vẫn còn giá trị sử dụng.
Tôi nên đợi ở sân ga nào?|Which platform should I wait on?|“Which platform” hỏi sân ga cụ thể; “on” đi với sân ga.
Chuyến tám giờ ba mươi đi từ sân ga số hai.|The eight thirty train leaves from platform two.|“Leaves from” là khởi hành từ; “platform two” là sân ga số hai.
Tôi sẽ xem bảng điện tử trước khi lên tàu.|I'll check the display before boarding.|“Before boarding” là trước khi lên tàu.
Bạn tôi cũng lỡ chuyến xe buýt.|My friend missed the bus too.|“Missed the bus” là lỡ xe; “too” là cũng.
Bạn ấy hỏi chuyến kế tiếp cách bao lâu.|She asks how long until the next bus.|“How long until” hỏi còn bao lâu đến chuyến sau.
Xe buýt tiếp theo đến sau mười lăm phút.|The next bus arrives in fifteen minutes.|“In fifteen minutes” nghĩa là mười lăm phút nữa.
Bạn ấy có thể đợi dưới mái che của trạm.|She can wait under the bus stop shelter.|“Under” là bên dưới; “shelter” là mái che.
Trong lúc chờ, bạn ấy nhắn cho người đang đợi mình.|While waiting, she texts the person who is expecting her.|“While waiting” chỉ lúc chờ; “texts” là nhắn tin.
Bạn ấy nói sẽ đến muộn một chút.|She says she'll be a little late.|“A little late” là muộn một chút.
Người kia trả lời rằng không sao.|The other person replies that it's okay.|“Replies that” dẫn lời đáp; “it's okay” là không sao.
Bạn tôi kiểm tra đúng số tuyến khi xe đến.|My friend checks the route number when the bus arrives.|“Route number” là số tuyến; “when” chỉ lúc xe đến.
Lần này bạn ấy đã lên đúng chuyến.|This time, she got on the right bus.|“This time” đối chiếu với lần lỡ; “got on” là lên xe.
Tôi sẽ đặt báo thức sớm hơn lần sau.|I'll set an earlier alarm next time.|“Earlier alarm” là báo thức sớm hơn; “next time” là lần sau.
''',
    "a2-07-08": '''
Bảng điện tử hiện chữ “Chậm mười phút”.|The display says, “Delayed by ten minutes.”|“Delayed by” nói khoảng thời gian chuyến bị trễ.
Điều đó có nghĩa là tàu chưa khởi hành đúng giờ.|That means the train isn't leaving on time.|“That means” giải thích thông báo; “on time” là đúng giờ.
Giờ khởi hành cũ là chín giờ.|The original departure time was nine.|“Original” là ban đầu; “departure time” là giờ khởi hành.
Giờ dự kiến mới là chín giờ mười.|The new expected time is nine ten.|“Expected time” là giờ dự kiến; “nine ten” là chín giờ mười.
Loa thông báo chuyến xe bị chậm vì mưa.|The announcement says the bus is delayed because of rain.|“Because of” đứng trước danh từ “rain” để nêu lý do.
Tôi nghe thấy cụm “khởi hành muộn”.|I heard the phrase “late departure.”|“Phrase” là cụm từ; “late departure” là khởi hành muộn.
Chúng ta nên kiểm tra lại số chuyến.|We should check the service number again.|“Should” đưa lời khuyên; “service number” là số chuyến.
Thông báo này dành cho chuyến số mười bảy.|This notice is for service number seventeen.|“For” xác định chuyến bị ảnh hưởng.
Vé của tôi là chuyến số mười chín.|My ticket is for service number nineteen.|“Is for” nối vé với số chuyến.
Vậy chuyến của tôi chưa có thông báo trễ.|So there is no delay notice for my service.|“So” rút kết luận; “delay notice” là thông báo trễ.
Nếu màn hình hiện “Đúng giờ”, xe vẫn chạy theo lịch.|If the screen says “On time,” the bus is running as scheduled.|“If” nêu điều kiện; “as scheduled” là theo lịch.
Màn hình vừa đổi sang “Chậm hai mươi phút”.|The screen just changed to “Delayed by twenty minutes.”|“Just changed” là vừa đổi; “by” chỉ thời lượng trễ.
Tôi sẽ báo cho người đang chờ tôi.|I'll tell the person waiting for me.|“Waiting for me” bổ nghĩa cho người đang đợi.
Tôi nhắn: “Xe của tôi sẽ đến muộn.”|I text, “My bus will arrive late.”|“Will arrive late” báo việc sẽ đến muộn.
Nhân viên nói có thể có cập nhật mới.|The staff say there may be another update.|“May be” chỉ khả năng; “another update” là thông tin mới.
Tôi sẽ nhìn bảng sau mười phút nữa.|I'll check the display again in ten minutes.|“In ten minutes” nghĩa là mười phút nữa.
Thông báo “Đổi sân ga” khác với “Chậm chuyến”.|“Platform change” is different from “delay.”|“Different from” dùng để phân biệt hai thông báo.
Nếu đổi sân ga, tôi phải đi đến sân ga mới.|If the platform changes, I have to go to the new one.|“If” nêu điều kiện; “the new one” thay cho sân ga mới.
Tôi hỏi nhân viên để chắc mình hiểu đúng.|I ask the staff to make sure I understand.|“To make sure” nêu mục đích hỏi; “understand” là hiểu.
Biết đọc thông báo giúp tôi không lỡ chuyến.|Understanding announcements helps me avoid missing my ride.|Cụm “Understanding announcements” làm chủ ngữ; “avoid missing” là tránh lỡ.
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
