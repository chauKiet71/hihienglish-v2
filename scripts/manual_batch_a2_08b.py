import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-08-03": '''
Khách sạn còn phòng vào cuối tuần này không?|Do you have any rooms available this weekend?|“Rooms available” là phòng còn trống; “this weekend” chỉ thời gian.
Chúng tôi muốn ở từ thứ Sáu đến Chủ nhật.|We'd like to stay from Friday to Sunday.|“From ... to” nêu khoảng ngày lưu trú.
Bạn cần phòng cho mấy đêm?|How many nights do you need a room for?|“How many nights” hỏi số đêm; “for” chỉ thời lượng.
Chúng tôi cần phòng cho hai đêm.|We need a room for two nights.|“For two nights” nêu thời gian đặt phòng.
Tối thứ Sáu vẫn còn phòng đôi.|A double room is still available on Friday night.|“Still available” là vẫn còn trống; “on” đi với đêm cụ thể.
Tối thứ Bảy khách sạn đã kín phòng.|The hotel is fully booked on Saturday night.|“Fully booked” nghĩa là hết phòng.
Vậy tôi có thể ở tối thứ Năm và thứ Sáu không?|Could I stay on Thursday and Friday nights instead?|“Instead” đưa phương án ngày khác; “could I” hỏi lịch sự.
Để tôi kiểm tra hai đêm đó.|Let me check those two nights.|“Let me check” là để tôi kiểm tra; “those two nights” chỉ hai đêm.
Cả hai đêm đều còn phòng.|We have rooms available on both nights.|“Both nights” là cả hai đêm; “available” là còn phòng.
Bạn có phòng hai giường đơn không?|Do you have a twin room?|“Twin room” là phòng có hai giường đơn.
Có một phòng hai giường đơn ở tầng ba.|There is one twin room on the third floor.|“There is” chỉ còn một phòng; “on” đi với tầng.
Tôi có thể đặt phòng đó ngay bây giờ không?|Can I book that room now?|“Book” là đặt trước; “now” là ngay bây giờ.
Bạn định nhận phòng ngày nào?|What date would you like to check in?|“Check in” là nhận phòng; “what date” hỏi ngày cụ thể.
Tôi sẽ nhận phòng vào thứ Năm ngày mười hai.|I'll check in on Thursday the twelfth.|“On” đi với ngày; “the twelfth” là ngày mười hai.
Bạn sẽ trả phòng vào thứ Bảy ngày mười bốn phải không?|You'll check out on Saturday the fourteenth, right?|“Check out” là trả phòng; “right?” xin xác nhận.
Đúng, chúng tôi ở đúng hai đêm.|Yes, we're staying for exactly two nights.|“Exactly” nhấn mạnh đúng hai đêm.
Tháng sau còn phòng vào các ngày tương tự không?|Are there rooms available on similar dates next month?|“Similar dates” là những ngày tương tự; “next month” là tháng sau.
Bạn có thể xem lịch phòng trống trên trang web.|You can check availability on the website.|“Availability” là tình trạng còn phòng.
Tôi sẽ lưu ngày nhận và trả phòng vào lịch.|I'll save the check-in and check-out dates in my calendar.|“Check-in” và “check-out” chỉ ngày nhận, trả phòng.
Cảm ơn bạn đã giúp tôi tìm ngày còn phòng.|Thank you for helping me find available dates.|Sau “thank you for” dùng động từ thêm “-ing”.
''',
    "a2-08-04": '''
Đoàn của bạn có bao nhiêu người?|How many people are in your group?|“How many people” hỏi số người; “group” là đoàn.
Chúng tôi có ba người lớn và một trẻ em.|There are three adults and one child in our group.|“There are” dùng để nêu thành phần nhóm.
Đứa trẻ mấy tuổi?|How old is the child?|“How old” hỏi tuổi; “child” là trẻ em.
Cháu mới năm tuổi.|The child is five years old.|“Five years old” là năm tuổi.
Bạn muốn ở chung một phòng không?|Would you like to stay in one room together?|“Would you like to” hỏi mong muốn lịch sự; “together” là chung.
Chúng tôi thích hai phòng gần nhau hơn.|We'd prefer two rooms close to each other.|“We'd prefer” là thích hơn; “close to each other” là gần nhau.
Một phòng cho hai người lớn được không?|Could we have one room for two adults?|“Could we have” yêu cầu lịch sự; “for two adults” nêu số khách.
Phòng kia dành cho một người lớn và trẻ em.|The other room is for one adult and the child.|“The other room” là phòng còn lại; “for” chỉ người ở.
Tôi sẽ kiểm tra phòng liền kề.|I'll check for rooms next to each other.|“Next to each other” nghĩa là sát nhau.
Chúng tôi đi cùng ông bà nữa.|My grandparents are coming with us too.|“Coming with us” là đi cùng; “too” là thêm nữa.
Vậy tổng cộng có sáu người.|That makes six people in total.|“In total” là tổng cộng; cộng thêm hai ông bà.
Chúng ta cần cập nhật số khách trên đơn đặt phòng.|We need to update the number of guests on the booking.|“Number of guests” là số khách; “booking” là đơn đặt.
Bạn muốn thêm phòng cho ông bà chứ?|Would you like another room for your grandparents?|“Another room” là thêm một phòng; “would you like” hỏi lịch sự.
Có, xin cho ông bà một phòng yên tĩnh.|Yes, please give them a quiet room.|“Please” làm yêu cầu lịch sự; “them” thay cho ông bà.
Ông tôi đi lại hơi khó khăn.|My grandfather has some trouble walking.|“Has trouble walking” nghĩa là đi lại khó khăn.
Phòng ông bà có thể ở tầng trệt không?|Could their room be on the ground floor?|“Could” hỏi khả năng; “ground floor” là tầng trệt.
Được, hiện còn một phòng tầng trệt.|Yes, one ground-floor room is still available.|“Still available” là vẫn còn trống.
Chúng tôi sẽ ghi đủ tên sáu người khi đặt phòng.|We'll enter all six names when we book.|“When we book” chỉ lúc đặt; “all six names” là đủ sáu tên.
Có cần thêm giường cho trẻ không?|Do you need an extra bed for the child?|“Extra bed” là giường thêm; “for the child” nêu người dùng.
Không, cháu sẽ ngủ chung giường với mẹ.|No, the child will share a bed with her mother.|“Share a bed with” là ngủ chung giường với ai.
''',
    "a2-08-05": '''
Khách sạn cho nhận phòng từ mấy giờ?|What time can we check in?|“Check in” là nhận phòng; “what time” hỏi giờ.
Bạn có thể nhận phòng từ hai giờ chiều.|You can check in from two in the afternoon.|“From two” chỉ giờ bắt đầu được nhận phòng.
Nếu tôi đến lúc mười hai giờ thì sao?|What if I arrive at noon?|“What if” hỏi cách xử lý tình huống; “at noon” là lúc trưa.
Bạn có thể gửi hành lý ở quầy lễ tân.|You can leave your luggage at the front desk.|“Leave your luggage” là gửi hành lý; “front desk” là quầy lễ tân.
Tôi có thể nhận phòng sớm hơn không?|Could I check in earlier?|“Could I” hỏi lịch sự; “earlier” là sớm hơn.
Điều đó tùy vào phòng còn trống.|That depends on room availability.|“Depends on” là tùy thuộc; “availability” là tình trạng phòng.
Hãy gọi cho khách sạn vào sáng hôm đó.|Please call the hotel that morning.|“That morning” chỉ buổi sáng của ngày nhận phòng.
Chúng tôi sẽ kiểm tra phòng đã sẵn sàng chưa.|We'll check if the room is ready.|“If the room is ready” hỏi phòng đã sẵn sàng chưa.
Tôi cần xuất trình giấy tờ gì khi nhận phòng?|What document do I need to show at check-in?|“Document” là giấy tờ; “at check-in” là lúc nhận phòng.
Hãy mang theo giấy tờ tùy thân của bạn.|Please bring your ID.|“ID” là giấy tờ tùy thân; “please bring” là lời nhắc lịch sự.
Thủ tục nhận phòng mất bao lâu?|How long does check-in take?|“How long” hỏi thời lượng; “check-in” là thủ tục nhận phòng.
Thông thường chỉ khoảng năm phút.|Usually, it takes about five minutes.|“Usually” chỉ thông thường; “about” là khoảng.
Nếu đến muộn buổi tối, tôi vẫn nhận phòng được chứ?|Can I still check in if I arrive late at night?|“Still” là vẫn; “if” nêu điều kiện đến muộn.
Có, quầy lễ tân mở cả đêm.|Yes, the front desk is open all night.|“All night” nghĩa là suốt đêm.
Tôi sẽ báo trước nếu chuyến bay bị chậm.|I'll let you know if my flight is delayed.|“Let you know” là báo; “if” nêu tình huống.
Xin cho tôi biết giờ trả phòng nữa.|Please tell me the check-out time too.|“Check-out time” là giờ trả phòng; “too” là thêm nữa.
Giờ trả phòng là mười một giờ sáng.|Check-out is at eleven in the morning.|“At eleven” nêu giờ; “check-out” là trả phòng.
Tôi có thể để hành lý sau khi trả phòng không?|Can I leave my luggage after check-out?|“After check-out” chỉ thời điểm sau khi trả phòng.
Có, chúng tôi có nơi giữ hành lý.|Yes, we have a place to store luggage.|“To store luggage” nêu mục đích của nơi đó.
Cảm ơn, giờ tôi biết cách sắp xếp giờ đến.|Thanks, now I know how to plan my arrival.|“How to plan” nghĩa là cách sắp xếp; “arrival” là lúc đến.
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
