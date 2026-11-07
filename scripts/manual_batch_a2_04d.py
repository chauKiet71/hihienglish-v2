import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-04-09": '''
Tôi nhắn lại để nhắc về cuộc hẹn ngày mai.|I'm texting to remind you about our meeting tomorrow.|“To remind” nêu mục đích nhắn tin; “about” chỉ cuộc hẹn.
Chúng ta sẽ gặp nhau vào sáng thứ Bảy.|We're meeting on Saturday morning.|“Are meeting” nói cuộc hẹn đã sắp xếp; “on” chỉ ngày.
Giờ gặp là chín giờ ba mươi.|The meeting time is nine thirty.|“Meeting time” là giờ gặp; “is” nối với giờ cụ thể.
Điểm hẹn là cổng phía đông của công viên.|The meeting place is the east gate of the park.|“East gate” là cổng phía đông; “of” nối với công viên.
Bạn có nhớ đường đến cổng đó không?|Do you remember the way to that gate?|“Remember the way” là nhớ đường đi.
Có, cổng đó ở cạnh hiệu thuốc.|Yes, it's next to the pharmacy.|“Next to” nghĩa là ở ngay bên cạnh.
Chúng ta sẽ mang theo bữa trưa phải không?|We're bringing lunch, aren't we?|Đuôi hỏi “aren't we?” dùng để xác nhận điều vừa nói.
Đúng, mỗi người mang đồ ăn của mình.|Yes, everyone is bringing their own food.|“Their own” là đồ ăn của riêng mỗi người.
Tôi sẽ mang một chai nước lớn.|I'll bring a large bottle of water.|“A bottle of” chỉ đơn vị nước; “I'll” nói kế hoạch.
Đừng quên mũ và kem chống nắng.|Don't forget your hat and sunscreen.|“Don't forget” là lời nhắc đừng quên.
Theo dự báo, trời sẽ nắng.|The forecast says it will be sunny.|“Will be sunny” là dự đoán thời tiết.
Chúng ta sẽ đi dạo trước khi ăn trưa.|We'll take a walk before lunch.|“Before lunch” chỉ việc đi dạo diễn ra trước bữa trưa.
Lan cũng sẽ tham gia cùng chúng ta.|Lan will join us too.|“Join us” là tham gia cùng; “too” là cũng.
Tôi đã gửi cho Lan giờ và địa điểm.|I sent Lan the time and place.|“Sent someone something” là gửi thông tin cho ai.
Nếu trời mưa, chúng ta sẽ nhắn lại.|If it rains, we'll message each other again.|“If” nêu điều kiện; “each other” là cho nhau.
Số điện thoại của tôi vẫn như cũ.|My phone number is still the same.|“Still the same” nghĩa là vẫn không thay đổi.
Tôi sẽ đến sớm để tìm chỗ ngồi.|I'll arrive early to find a place to sit.|“To find” nêu mục đích đến sớm.
Bạn có thể gọi nếu không thấy tôi.|You can call if you can't see me.|“If” nêu tình huống cần gọi điện.
Vậy là chín giờ ba mươi ở cổng phía đông.|So it's nine thirty at the east gate.|“So” tóm lại giờ và nơi gặp.
Đúng rồi, hẹn gặp bạn ngày mai.|That's right. See you tomorrow.|“That's right” xác nhận; “see you” là lời hẹn.
''',
    "a2-04-10": '''
Chào Hương, tôi muốn mời bạn đến bữa tiệc nhỏ.|Hi Huong, I'd like to invite you to a small party.|“I'd like to invite” là mở lời mời lịch sự.
Tiệc sẽ diễn ra tại nhà tôi tối thứ Sáu.|The party will be at my house on Friday evening.|“Will be” nói thời gian và địa điểm sắp tới.
Chúng tôi sẽ bắt đầu lúc bảy giờ.|We'll start at seven.|“We'll start” nói giờ bắt đầu; “at” đứng trước giờ.
Bạn có thể đến cùng em gái.|You can bring your younger sister.|“Can bring” cho biết người được mời thêm.
Hãy cho tôi biết nếu bạn đến được nhé.|Please let me know if you can come.|“Let me know” là báo cho tôi; “if” nêu điều kiện.
Chào Quân, bạn có muốn đi xem tranh với tôi không?|Hi Quan, would you like to see an art exhibition with me?|“Would you like to” là mẫu mời lịch sự.
Triển lãm mở cửa vào sáng Chủ nhật.|The exhibition opens on Sunday morning.|Thì hiện tại diễn tả giờ mở cửa theo lịch.
Chúng ta có thể gặp lúc mười giờ.|We could meet at ten o'clock.|“Could” gợi ý giờ; “at” chỉ thời điểm.
Vé vào cửa miễn phí.|Admission is free.|“Admission” là việc vào cửa; “is free” là miễn phí.
Nếu bạn thích, hãy nhắn lại cho tôi.|If you're interested, please text me back.|“Text me back” là nhắn tin trả lời; “if” nêu điều kiện.
Chào cô Lan, em muốn mời cô dự buổi diễn của lớp.|Hello Ms. Lan, I'd like to invite you to our class performance.|“I'd like to invite” thể hiện lời mời kính trọng.
Buổi diễn sẽ bắt đầu lúc năm giờ chiều thứ Tư.|The performance will start at five on Wednesday afternoon.|“Will start” nói giờ bắt đầu trong tương lai.
Nó sẽ diễn ra trong hội trường của trường.|It will take place in the school hall.|“Take place” nghĩa là diễn ra; “in” chỉ trong hội trường.
Chúng em rất vui nếu cô có thể đến.|We'd be very happy if you could come.|“If you could come” là cách mời lịch sự.
Em cảm ơn cô đã dành thời gian đọc tin nhắn.|Thank you for taking the time to read this message.|Sau “thank you for” dùng động từ thêm “-ing”.
Chào bạn, chúng tôi mời bạn chơi bóng chiều thứ Bảy.|Hi, we'd like to invite you to play football on Saturday afternoon.|“We'd like to invite” là lời mời từ nhiều người.
Chúng tôi gặp ở sân gần thư viện lúc ba giờ.|We're meeting at the field near the library at three.|“Are meeting” chỉ kế hoạch đã sắp xếp.
Bạn không cần mang bóng vì chúng tôi đã có.|You don't need to bring a ball because we have one.|“Don't need to” là không cần; “because” nêu lý do.
Nếu có thể tham gia, hãy nhắn trước tối thứ Sáu.|If you can join us, please reply by Friday evening.|“By Friday evening” là hạn cuối để trả lời.
Hy vọng sẽ gặp bạn trên sân.|I hope to see you on the field.|“Hope to see” là mong gặp; “on the field” là trên sân.
''',
    "a2-04-11": '''
Chào Hoa, bạn có rảnh chiều thứ Sáu không?|Hi Hoa, are you free on Friday afternoon?|“Are you free” hỏi thời gian rảnh; “on” chỉ ngày.
Tôi rảnh sau bốn giờ, có chuyện gì vậy?|I'm free after four. What's up?|“After four” là sau bốn giờ; “what's up?” hỏi có việc gì.
Bạn có muốn cùng tôi đến buổi hòa nhạc ở trường không?|Would you like to come to the school concert with me?|“Would you like to” mở lời mời lịch sự.
Nghe thú vị đấy, buổi diễn bắt đầu lúc mấy giờ?|That sounds fun. What time does it start?|“Sounds fun” là nghe vui; “what time” hỏi giờ.
Buổi diễn bắt đầu lúc năm giờ ba mươi.|It starts at five thirty.|“Starts” dùng với “it” số ít; “at” chỉ giờ.
Vậy tôi có đủ thời gian để đến.|Then I have enough time to get there.|“Enough time to” là đủ thời gian để làm gì.
Tôi rất vui nếu bạn đi cùng.|I'd be happy if you came with me.|“I'd be happy if” là cách nói lời mời nhẹ nhàng.
Cảm ơn bạn đã mời, tôi muốn đi.|Thanks for inviting me. I'd love to go.|“I'd love to” diễn tả sự vui vẻ nhận lời.
Chúng ta có cần mua vé không?|Do we need to buy tickets?|“Need to” hỏi việc cần làm; “tickets” là vé.
Không, học sinh được vào miễn phí.|No, students can get in for free.|“Get in for free” nghĩa là được vào miễn phí.
Vậy chúng ta gặp nhau ở đâu?|So where shall we meet?|“Shall we” hỏi kế hoạch chung; “where” hỏi địa điểm.
Hãy gặp ở cổng chính của trường.|Let's meet at the main school gate.|“Let's” đề nghị; “at” chỉ điểm hẹn.
Năm giờ có hợp với bạn không?|Does five o'clock work for you?|“Work for you” hỏi giờ có phù hợp không.
Có, tôi sẽ có mặt lúc năm giờ.|Yes, I'll be there at five.|“I'll be there” xác nhận sẽ đến đúng chỗ hẹn.
Tôi sẽ mang theo chương trình buổi diễn.|I'll bring the concert program.|“Bring” là mang theo; “program” là tờ chương trình.
Tôi sẽ đem một chai nước.|I'll bring a bottle of water.|“A bottle of” chỉ một chai; “water” là nước.
Em trai tôi có thể đi cùng không?|Can my younger brother come too?|“Can ... come too” hỏi có được đi cùng thêm không.
Được chứ, em ấy chắc sẽ thích âm nhạc.|Of course. He'll probably enjoy the music.|“Probably” diễn tả khả năng khá cao.
Tuyệt, tôi sẽ nói cho em ấy biết.|Great, I'll let him know.|“Let him know” nghĩa là báo cho em ấy.
Hẹn gặp hai bạn ở cổng lúc năm giờ.|See you both at the gate at five.|“Both” chỉ hai anh em; “at” chỉ nơi và giờ.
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
