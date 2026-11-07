import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-08-12": '''
Hãy đọc các tin nhắn về đặt phòng của gia đình Lan.|Read the messages about Lan's family hotel booking.|“About” nêu chủ đề tin nhắn; “booking” là việc đặt phòng.
Gia đình Lan muốn đi chơi từ ngày sáu đến ngày tám tháng Tám.|Lan's family wants to travel from August sixth to August eighth.|“From ... to” nêu khoảng ngày; “wants to travel” là muốn đi chơi.
Lan hỏi khách sạn còn phòng trong hai đêm đó không.|Lan asks if the hotel has a room for those two nights.|“Asks if” dẫn câu hỏi có hoặc không; “two nights” là hai đêm.
Nhân viên hỏi đoàn có bao nhiêu khách.|The clerk asks how many guests are coming.|“How many guests” hỏi số khách; “are coming” là sẽ đến.
Lan nói có hai người lớn và hai trẻ em.|Lan says there are two adults and two children.|“There are” dùng để nêu số người.
Một bé bảy tuổi, bé kia mười tuổi.|One child is seven, and the other is ten.|“The other” chỉ đứa trẻ còn lại.
Lan muốn một phòng cho cả gia đình.|Lan wants one room for the whole family.|“For the whole family” nêu người sẽ ở.
Nhân viên kiểm tra phòng gia đình.|The clerk checks the family rooms.|“Family rooms” là loại phòng cho gia đình; “checks” là kiểm tra.
Đêm ngày sáu còn một phòng gia đình.|One family room is available on the night of the sixth.|“Available” nghĩa là còn phòng; “the sixth” là ngày sáu.
Nhưng đêm ngày bảy đã kín phòng.|But the hotel is fully booked on the night of the seventh.|“Fully booked” nghĩa là hết phòng; “but” nêu trở ngại.
Lan hỏi ngày tám và chín còn phòng không.|Lan asks if the eighth and ninth are available.|“Asks if” hỏi tình trạng còn phòng của hai ngày.
Nhân viên nói cả hai đêm đều còn phòng.|The clerk says both nights are available.|“Both nights” là cả hai đêm; “available” là còn.
Gia đình có thể nhận phòng ngày tám.|The family can check in on the eighth.|“Check in” là nhận phòng; “on” đi với ngày.
Họ sẽ trả phòng vào ngày mười.|They will check out on the tenth.|“Check out” là trả phòng; ở đêm mùng tám và chín.
Lan hỏi phòng có đủ giường không.|Lan asks if the room has enough beds.|“Enough beds” là đủ giường cho khách.
Phòng có một giường lớn và hai giường nhỏ.|The room has one large bed and two small beds.|“Has” nêu đồ trong phòng; liệt kê loại giường.
Hai người lớn sẽ ngủ trên giường lớn.|The adults will sleep in the large bed.|“Will sleep” nói sắp xếp tương lai; “in” đi với giường.
Mỗi trẻ sẽ có một giường nhỏ.|Each child will have a small bed.|“Each child” là mỗi trẻ, dùng động từ số ít.
Lan xác nhận lại có bốn khách trong hai đêm.|Lan confirms four guests for two nights.|“Confirms” là xác nhận; “for two nights” nêu thời gian.
Nhân viên gửi thông tin ngày mới cho Lan.|The clerk sends Lan the new dates.|“Sends someone something” là gửi thông tin cho ai.
''',
    "a2-08-13": '''
Tôi có thể nhận phòng lúc mấy giờ?|What time can I check in?|“Check in” là nhận phòng; “what time” hỏi giờ.
Bạn có thể nhận phòng từ ba giờ chiều.|You can check in from three in the afternoon.|“From three” chỉ giờ bắt đầu được nhận phòng.
Chuyến tàu của tôi đến lúc một giờ.|My train arrives at one o'clock.|Thì hiện tại diễn tả lịch tàu đã định.
Tôi có thể đến khách sạn trước giờ nhận phòng không?|Can I come to the hotel before check-in time?|“Before check-in time” là trước giờ nhận phòng.
Có, chúng tôi có thể giữ hành lý cho bạn.|Yes, we can store your luggage.|“Store your luggage” là giữ hành lý.
Tôi có thể ngồi đợi ở sảnh không?|Can I wait in the lobby?|“In the lobby” là trong sảnh; “can I” hỏi khả năng.
Tất nhiên, sảnh có ghế và nước uống.|Of course. The lobby has seats and drinking water.|“Has” nêu tiện nghi ở sảnh.
Tôi muốn hỏi phòng có Wi-Fi miễn phí không.|I'd like to know if the room has free Wi-Fi.|“I'd like to know if” mở câu hỏi lịch sự.
Có, mật khẩu được ghi trên thẻ phòng.|Yes, the password is on the room card.|“On the room card” là trên thẻ phòng.
Phòng có bàn để tôi làm việc chứ?|Is there a desk in the room for work?|“Is there” hỏi có; “for work” nêu mục đích.
Có một chiếc bàn nhỏ cạnh cửa sổ.|There's a small desk beside the window.|“Beside” nghĩa là bên cạnh; “there's” là có.
Tôi cũng cần một chiếc đèn đọc sách.|I also need a reading lamp.|“Also” là cũng; “reading lamp” là đèn đọc sách.
Chiếc đèn nằm trên bàn đầu giường.|The lamp is on the bedside table.|“Bedside table” là bàn đầu giường; “on” là ở trên.
Tôi có thể xin thêm một chiếc chăn không?|Could I have an extra blanket?|“Could I have” là yêu cầu lịch sự; “extra” là thêm.
Được, chúng tôi sẽ mang lên phòng.|Sure, we'll bring one up to your room.|“Bring one up” là mang một chiếc lên phòng.
Khách sạn có thang máy lên tầng năm không?|Is there a lift to the fifth floor?|“Lift” là thang máy; “to the fifth floor” chỉ tầng đến.
Có, thang máy ở bên trái quầy lễ tân.|Yes, the lift is to the left of the front desk.|“To the left of” chỉ vị trí bên trái.
Tôi sẽ nhận phòng lúc ba giờ sau khi ăn trưa.|I'll check in at three after lunch.|“At three” chỉ giờ; “after lunch” là sau bữa trưa.
Chúng tôi sẽ chuẩn bị phòng sẵn cho bạn.|We'll have the room ready for you.|“Have ... ready” là chuẩn bị sẵn.
Cảm ơn bạn đã giải thích giờ và tiện nghi.|Thank you for explaining the time and facilities.|Sau “thank you for” dùng động từ thêm “-ing”.
''',
    "a2-08-14": '''
Tôi đã đặt một phòng ở khách sạn ven hồ.|I booked a room at a hotel by the lake.|“Booked” là đã đặt; “by the lake” là ven hồ.
Ban đầu tôi định ở từ thứ Hai đến thứ Tư.|At first, I planned to stay from Monday to Wednesday.|“From ... to” nêu khoảng ngày; “at first” là ban đầu.
Tôi nhận được email xác nhận vào buổi tối.|I received a confirmation email that evening.|“Confirmation email” là thư xác nhận; “received” là đã nhận.
Email ghi hai đêm ở phòng giường đôi.|The email listed two nights in a double room.|“Listed” nghĩa là ghi thông tin; “double room” là phòng giường đôi.
Tôi kiểm tra tên và số điện thoại của mình.|I checked my name and phone number.|“Checked” là đã kiểm tra; hai thông tin cá nhân.
Tất cả thông tin đều đúng.|All the details were correct.|“Details” là thông tin; “correct” là đúng.
Hôm sau, lịch làm việc của tôi thay đổi.|The next day, my work schedule changed.|“The next day” chỉ ngày sau; “changed” là đã đổi.
Tôi phải ở nhà cả ngày thứ Hai.|I had to stay home all day Monday.|“Had to” diễn tả việc bắt buộc; “all day Monday” là cả ngày thứ Hai.
Vì thế tôi không thể nhận phòng hôm đó.|So I couldn't check in that day.|“So” nêu kết quả; “couldn't” là không thể.
Tôi gọi cho khách sạn để đổi ngày.|I called the hotel to change the dates.|“To change” nêu mục đích gọi; “dates” là các ngày.
Tôi đề nghị chuyển sang thứ Ba đến thứ Năm.|I asked to move my stay from Tuesday to Thursday.|“From ... to” nêu khoảng ngày lưu trú mới.
Nhân viên kiểm tra phòng trống cho hai đêm mới.|The clerk checked availability for the two new nights.|“Availability” là tình trạng còn phòng; “two new nights” là hai đêm mới.
May mắn là phòng vẫn còn trống.|Luckily, the room was still available.|“Luckily” là may mắn; “still available” là vẫn còn.
Tôi giữ nguyên loại phòng và số khách.|I kept the same room type and number of guests.|“Kept the same” nghĩa là giữ nguyên.
Nhân viên gửi email xác nhận mới cho tôi.|The clerk sent me a new confirmation email.|“Sent me” là gửi cho tôi; “new” là mới.
Tôi đọc lại ngày nhận phòng là thứ Ba.|I checked that the new check-in day was Tuesday.|“Checked that” là kiểm tra lại thông tin.
Ngày trả phòng là thứ Năm.|The check-out day was Thursday.|“Check-out day” là ngày trả phòng.
Tôi lưu email mới vào điện thoại.|I saved the new email on my phone.|“Saved” là đã lưu; “on my phone” là trong điện thoại.
Tôi cũng sửa ngày trong lịch cá nhân.|I also changed the dates in my calendar.|“Also” là cũng; “changed” là đã sửa.
Nhờ xác nhận lại, tôi không đến nhầm ngày.|Checking again helped me avoid arriving on the wrong day.|“Helped me avoid” nghĩa là giúp tránh; “wrong day” là nhầm ngày.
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
