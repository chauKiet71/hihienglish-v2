import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-08-06": '''
Tôi muốn hỏi về các tiện nghi trong phòng.|I'd like to ask about the room facilities.|“I'd like to ask” là cách hỏi lịch sự; “facilities” là tiện nghi.
Phòng có kết nối Wi-Fi không?|Does the room have Wi-Fi?|“Does ... have” hỏi phòng có tiện nghi nào.
Có, Wi-Fi miễn phí trong mọi phòng.|Yes, Wi-Fi is free in every room.|“Free” là miễn phí; “every room” là mọi phòng.
Tôi có thể xin mật khẩu ở đâu?|Where can I get the password?|“Where can I get” hỏi nơi lấy; “password” là mật khẩu.
Mật khẩu được ghi trên thẻ phòng.|The password is printed on the room card.|“Is printed on” nghĩa là được in trên.
Trong phòng có máy điều hòa không?|Is there air conditioning in the room?|“Is there” hỏi có; “air conditioning” là máy điều hòa.
Có, bạn có thể điều chỉnh nhiệt độ.|Yes, you can change the temperature.|“Can change” là có thể điều chỉnh; “temperature” là nhiệt độ.
Tôi muốn một phòng có bàn làm việc.|I'd like a room with a desk.|“With a desk” bổ nghĩa cho loại phòng cần.
Chúng tôi có một phòng như vậy ở tầng hai.|We have a room like that on the second floor.|“Like that” nghĩa là như vậy; “on” đi với tầng.
Phòng đó có ấm đun nước không?|Does that room have a kettle?|“Kettle” là ấm đun nước; “does ... have” hỏi tiện nghi.
Có, ấm nằm cạnh những chiếc cốc.|Yes, the kettle is next to the cups.|“Next to” nghĩa là bên cạnh; “cups” là cốc.
Tôi có thể xin thêm một chiếc gối không?|Could I have an extra pillow?|“Could I have” là yêu cầu lịch sự; “extra” là thêm.
Được, tôi sẽ nhờ nhân viên mang lên.|Of course. I'll ask a staff member to bring one up.|“Bring one up” là mang một chiếc lên phòng.
Phòng tắm có khăn sạch chứ?|Are there clean towels in the bathroom?|“Are there” hỏi sự hiện diện của nhiều khăn.
Có hai khăn tắm và hai khăn mặt.|There are two bath towels and two face towels.|“There are” đi với nhiều vật; phân biệt hai loại khăn.
Tôi cần ổ cắm gần giường.|I need a socket near the bed.|“Near” chỉ vị trí; “socket” là ổ cắm.
Phòng bên phải có ổ cắm ở hai bên giường.|The room on the right has sockets on both sides of the bed.|“Both sides” là cả hai bên; “has” chỉ có.
Khách sạn có thang máy không?|Does the hotel have a lift?|“Lift” là thang máy; “does ... have” hỏi tiện nghi chung.
Có, thang máy ở cuối hành lang.|Yes, the lift is at the end of the hall.|“At the end of” nghĩa là ở cuối hành lang.
Cảm ơn, phòng này có những thứ tôi cần.|Thanks, this room has what I need.|“What I need” nghĩa là những thứ tôi cần.
''',
    "a2-08-07": '''
Tôi muốn xác nhận đặt phòng của mình.|I'd like to confirm my reservation.|“Confirm my reservation” là xác nhận đặt phòng.
Tên người đặt là Nguyễn Mai.|The booking is under the name Nguyen Mai.|“Under the name” nghĩa là đặt dưới tên ai.
Tôi đặt một phòng đôi cho hai đêm.|I booked a double room for two nights.|“Booked” là đã đặt; “for two nights” chỉ thời gian.
Ngày nhận phòng là mười lăm tháng Bảy.|My check-in date is July fifteenth.|“Check-in date” là ngày nhận phòng; “July fifteenth” là ngày 15/7.
Ngày trả phòng là mười bảy tháng Bảy.|My check-out date is July seventeenth.|“Check-out date” là ngày trả phòng; cách hai đêm.
Bạn có thể kiểm tra thông tin đó không?|Could you check those details, please?|“Could you” nhờ lịch sự; “details” là các thông tin.
Tôi thấy đặt phòng của bạn trong hệ thống.|I can see your reservation in our system.|“Reservation” là đặt phòng; “in our system” là trong hệ thống.
Phòng của bạn có một giường lớn.|Your room has one large bed.|“Has” nêu đặc điểm của phòng.
Giá phòng đã bao gồm bữa sáng.|Breakfast is included in the room price.|“Is included” nghĩa là đã bao gồm.
Tôi muốn chắc rằng phòng không hút thuốc.|I want to make sure the room is non-smoking.|“Make sure” là kiểm tra cho chắc; “non-smoking” là không hút thuốc.
Đúng, đó là phòng không hút thuốc.|Yes, it's a non-smoking room.|“It's” thay cho phòng; “non-smoking” mô tả phòng.
Số xác nhận của tôi là bốn hai sáu một.|My confirmation number is four two six one.|“Confirmation number” là mã xác nhận; đọc từng chữ số.
Tôi đã nhận thư xác nhận qua email.|I received the confirmation email.|“Received” là đã nhận; “confirmation email” là thư xác nhận.
Tôi có cần in thư đó không?|Do I need to print it?|“Print it” là in thư; “need to” hỏi sự cần thiết.
Bạn có thể đưa thư trên điện thoại.|You can show it on your phone.|“Show it” là trình thư; “on your phone” là trên điện thoại.
Tôi cũng sẽ mang theo giấy tờ tùy thân.|I'll bring my ID as well.|“As well” nghĩa là cũng; “ID” là giấy tờ tùy thân.
Tôi sẽ đến khoảng ba giờ chiều.|I'll arrive around three in the afternoon.|“Around three” nêu giờ dự kiến gần đúng.
Chúng tôi sẽ chuẩn bị phòng sẵn cho bạn.|We'll have the room ready for you.|“Have the room ready” nghĩa là chuẩn bị phòng sẵn.
Tốt, mọi thông tin đều đúng.|Great, all the details are correct.|“All the details” là toàn bộ thông tin; “correct” là đúng.
Cảm ơn bạn đã xác nhận đặt phòng.|Thank you for confirming my reservation.|Sau “thank you for” dùng động từ thêm “-ing”.
''',
    "a2-08-08": '''
Tôi cần đổi ngày lưu trú của mình.|I need to change the dates of my stay.|“Dates of my stay” là ngày lưu trú; “need to” là cần.
Tôi đã đặt phòng từ thứ Sáu đến Chủ nhật.|I booked a room from Friday to Sunday.|“From ... to” nêu khoảng ngày đã đặt.
Bây giờ tôi muốn đến sớm hơn một ngày.|Now I'd like to arrive one day earlier.|“One day earlier” là sớm hơn một ngày.
Tôi có thể nhận phòng vào thứ Năm không?|Could I check in on Thursday?|“Could I” hỏi lịch sự; “check in” là nhận phòng.
Để tôi kiểm tra phòng trống tối thứ Năm.|Let me check availability for Thursday night.|“Availability” là tình trạng còn phòng; “for” chỉ đêm.
Vẫn còn một phòng cùng loại.|There is still a room of the same type available.|“Same type” là cùng loại; “available” là còn trống.
Vậy tôi muốn thêm tối thứ Năm vào đặt phòng.|Then I'd like to add Thursday night to my booking.|“Add ... to” là thêm vào; “booking” là đặt phòng.
Bạn sẽ ở tổng cộng ba đêm.|You'll stay for three nights in total.|“In total” là tổng cộng; từ thứ Năm đến Chủ nhật là ba đêm.
Ngày trả phòng vẫn là Chủ nhật, đúng không?|Your check-out date is still Sunday, right?|“Still” hỏi ngày trả phòng có giữ nguyên; “right?” xác nhận.
Đúng, tôi không đổi ngày về.|Yes, I'm not changing my departure date.|“Departure date” là ngày rời đi; “not changing” là không đổi.
Tôi cũng muốn hỏi về việc dời cả chuyến đi.|I'd also like to ask about moving the whole trip.|“Moving the whole trip” là dời toàn bộ chuyến.
Nếu tuần này bận, tôi có thể chuyển sang tuần sau không?|If I'm busy this week, can I move it to next week?|“If” nêu điều kiện; “move it to” là chuyển sang.
Tuần sau có phòng vào các ngày tương tự.|We have rooms on similar dates next week.|“Similar dates” là các ngày tương tự.
Tôi cần quyết định trước tối mai.|I need to decide by tomorrow evening.|“By tomorrow evening” là hạn chót quyết định.
Xin hãy giữ thay đổi thêm tối thứ Năm trước.|Please keep the change for Thursday night for now.|“For now” nghĩa là tạm thời; “keep the change” là giữ thay đổi.
Tôi sẽ gọi lại nếu cần dời sang tuần sau.|I'll call again if I need to move it to next week.|“If” nêu tình huống; “call again” là gọi lại.
Bạn có thể gửi thông tin mới qua email không?|Could you email me the updated details?|“Updated details” là thông tin đã sửa; “could you” nhờ lịch sự.
Tôi sẽ kiểm tra lại ngày nhận và trả phòng.|I'll check the check-in and check-out dates again.|“Check-in” và “check-out” phân biệt nhận, trả phòng.
Giá mới có cao hơn vì thêm một đêm không?|Is the new price higher because of the extra night?|“Because of” nêu nguyên nhân; “extra night” là đêm thêm.
Có, tổng giá tăng đúng bằng giá một đêm.|Yes, the total goes up by the cost of one night.|“Goes up by” là tăng thêm một mức; “cost” là chi phí.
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
