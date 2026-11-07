import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-03-03": '''
Cuối tuần này chúng ta nên đi đâu?|Where should we go this weekend?|“Where” hỏi địa điểm; “should” dùng để xin ý kiến.
Tôi muốn đến vườn bách thảo.|I'd like to visit the botanical garden.|“I'd like to” diễn tả mong muốn; “botanical garden” là vườn bách thảo.
Nơi đó cách nhà bạn bao xa?|How far is it from your house?|“How far” hỏi khoảng cách; “from” chỉ điểm xuất phát.
Nó cách nhà tôi khoảng bốn cây số.|It's about four kilometers from my house.|“About” là khoảng; “from my house” chỉ điểm đo.
Chúng ta có thể đi bằng xe buýt.|We can get there by bus.|“Get there” là đến đó; “by bus” chỉ phương tiện.
Tôi thích công viên gần nhà hơn.|I prefer the park near my house.|“Prefer” là thích hơn; “near my house” bổ nghĩa cho công viên.
Vì sao bạn thích công viên hơn?|Why do you prefer the park?|“Why” hỏi lý do; “prefer” là thích hơn.
Vào công viên không mất tiền.|It doesn't cost anything to enter the park.|“Doesn't cost anything” nghĩa là không tốn tiền.
Nhưng vườn bách thảo có nhiều loài cây lạ.|But the botanical garden has many unusual plants.|“But” nối ý khác; “unusual” là lạ, ít gặp.
Chúng ta muốn đi dạo hay tìm hiểu cây cối?|Do we want to take a walk or learn about plants?|“Or” đưa ra hai mục đích để chọn.
Tôi muốn tìm hiểu cây cối.|I'd like to learn about plants.|“Learn about” nghĩa là tìm hiểu về một chủ đề.
Vậy vườn bách thảo phù hợp hơn.|Then the botanical garden is a better choice.|“Then” rút ra kết luận; “better choice” là lựa chọn phù hợp hơn.
Ở đó có chỗ ăn trưa không?|Is there a place to have lunch there?|“Is there” hỏi sự tồn tại; “to have lunch” nêu mục đích.
Có một quán nhỏ gần cổng.|There's a small café near the entrance.|“There's” nghĩa là có; “near the entrance” là gần cổng vào.
Chúng ta cũng có thể mang đồ ăn theo.|We could bring our own food too.|“Could” gợi ý khả năng; “our own” là tự chuẩn bị.
Vườn bách thảo mở cửa lúc mấy giờ?|What time does the botanical garden open?|Sau “does” dùng “open” nguyên mẫu.
Nó mở cửa lúc tám giờ sáng.|It opens at eight in the morning.|“Opens” thêm “-s” vì chủ ngữ “it” số ít.
Chúng ta nên gặp nhau ở cổng chính.|We should meet at the main gate.|“Should” đưa ra đề xuất; “at” chỉ địa điểm gặp.
Được, tôi sẽ tìm đường xe buýt trước.|Okay, I'll check the bus route first.|“I'll check” nói việc sẽ làm; “bus route” là tuyến xe buýt.
Tôi rất mong được đến nơi đó.|I'm really looking forward to going there.|Sau “look forward to” dùng động từ thêm “-ing”.
''',
    "a2-03-04": '''
Chúng ta sẽ gặp nhau vào thứ Bảy lúc mấy giờ?|What time shall we meet on Saturday?|“What time” hỏi giờ; “shall we” hỏi kế hoạch chung.
Chín giờ sáng có quá sớm không?|Is nine in the morning too early?|“Too early” nghĩa là quá sớm; “is” mở câu hỏi.
Chín giờ được, nhưng tôi phải ăn sáng trước.|Nine is fine, but I need breakfast first.|“But” nối điều chấp nhận với điều kiện của người nói.
Vậy chúng ta gặp lúc chín giờ ba mươi nhé.|Then let's meet at nine thirty.|“Let's” đề nghị cùng làm; “at” chỉ giờ.
Xe buýt khởi hành lúc chín giờ bốn mươi lăm.|The bus leaves at nine forty-five.|Thì hiện tại có thể nói giờ cố định theo lịch.
Chúng ta cần có mặt ở trạm trước giờ đó.|We need to be at the stop before then.|“Need to” là cần; “before then” là trước giờ đó.
Tôi sẽ đến sớm mười phút.|I'll arrive ten minutes early.|“Ten minutes early” là sớm mười phút.
Bạn sẽ mất bao lâu để đến trạm?|How long will it take you to get to the stop?|“How long will it take” hỏi thời gian di chuyển.
Tôi cần khoảng mười lăm phút đi bộ.|It takes me about fifteen minutes to walk there.|Mẫu “It takes me ... to” nói thời gian cần thiết.
Vậy bạn nên rời nhà lúc chín giờ.|Then you should leave home at nine.|“Should” nêu lời khuyên; “at nine” chỉ giờ rời nhà.
Chuyến xe đến bảo tàng mất nửa tiếng.|The bus ride to the museum takes half an hour.|“Takes half an hour” là mất nửa tiếng.
Chúng ta sẽ đến nơi khoảng mười giờ mười lăm.|We'll get there at about ten fifteen.|“At about” nghĩa là vào khoảng giờ đó.
Bảo tàng mở cửa lúc mười giờ.|The museum opens at ten.|“Opens” dùng với lịch mở cửa cố định.
Chúng ta có thể tham quan đến trưa.|We can look around until noon.|“Until noon” nghĩa là cho đến buổi trưa.
Bạn muốn ăn trưa lúc mấy giờ?|What time would you like to have lunch?|“Would you like to” hỏi ý muốn lịch sự.
Khoảng mười hai giờ ba mươi là vừa.|Around twelve thirty sounds good.|“Around” là khoảng; “sounds good” là nghe ổn.
Sau bữa trưa tôi có thể ở lại thêm một tiếng.|After lunch, I can stay for another hour.|“Another hour” là thêm một tiếng; “for” chỉ thời lượng.
Tôi cần về nhà trước ba giờ chiều.|I need to be home before three in the afternoon.|“Need to” nêu yêu cầu; “before” chỉ hạn chót.
Vậy chúng ta sẽ rời bảo tàng lúc hai giờ.|Then we'll leave the museum at two.|“We'll leave” nói kế hoạch; “at two” chỉ giờ.
Tốt, cả hai chúng ta đều có đủ thời gian.|Good, we both have enough time.|“Both” chỉ hai người; “enough time” là đủ thời gian.
''',
    "a2-03-05": '''
Chúng ta cần tính tiền cho chuyến đi.|We need to work out the cost of the trip.|“Work out the cost” nghĩa là tính tổng chi phí.
Vé xe buýt giá bao nhiêu?|How much is the bus ticket?|“How much” hỏi giá tiền; “ticket” là vé.
Vé một lượt là mười nghìn đồng.|A one-way ticket costs ten thousand dong.|“Costs” chỉ giá; “one-way” là một lượt.
Vậy vé khứ hồi là hai mươi nghìn đồng.|So a return ticket costs twenty thousand dong.|“So” nêu kết quả tính toán; “return ticket” là vé khứ hồi.
Vé vào bảo tàng có giá ba mươi nghìn đồng.|The museum ticket costs thirty thousand dong.|“Costs” đi với chủ ngữ số ít “ticket”.
Học sinh có được giảm giá không?|Is there a student discount?|“Is there” hỏi có hay không; “student discount” là giảm giá học sinh.
Có, học sinh chỉ trả hai mươi nghìn đồng.|Yes, students only pay twenty thousand dong.|“Only” nhấn mạnh số tiền sau giảm giá.
Bạn nhớ mang thẻ học sinh nhé.|Remember to bring your student card.|“Remember to” là nhớ làm gì; “student card” là thẻ học sinh.
Chúng ta cũng cần tiền ăn trưa.|We also need money for lunch.|“Also” là cũng; “for lunch” nêu khoản chi.
Một suất ăn ở đó khoảng bốn mươi nghìn đồng.|A meal there is about forty thousand dong.|“About” chỉ mức giá ước lượng.
Tôi có thể mang bánh mì từ nhà.|I can bring a sandwich from home.|“Can bring” là có thể mang; “from home” chỉ nguồn.
Như vậy bạn sẽ tiết kiệm tiền ăn trưa.|That way, you'll save money on lunch.|“That way” là bằng cách đó; “save money” là tiết kiệm.
Tôi muốn mua một chai nước nữa.|I want to buy a bottle of water too.|“Too” nghĩa là thêm nữa; “a bottle of” chỉ đơn vị.
Nước có giá khoảng mười nghìn đồng.|Water costs about ten thousand dong.|“Costs” nói giá; “about” là khoảng.
Tổng chi phí của tôi sẽ là bao nhiêu?|What will my total cost be?|“Total cost” là tổng chi phí; “will” hỏi dự tính.
Nếu mang đồ ăn, bạn cần khoảng năm mươi nghìn đồng.|If you bring food, you'll need about fifty thousand dong.|“If” nêu điều kiện; 20 nghìn xe, 20 nghìn vé, 10 nghìn nước.
Tôi sẽ mang thêm một ít tiền phòng khi cần.|I'll bring a little extra money just in case.|“Just in case” nghĩa là phòng khi cần.
Chúng ta không cần mua quà lưu niệm.|We don't need to buy souvenirs.|“Don't need to” là không cần; “souvenirs” là quà lưu niệm.
Tôi sẽ ghi các khoản chi vào điện thoại.|I'll write the costs down on my phone.|“Write ... down” là ghi lại; “on my phone” chỉ nơi ghi.
Lập ngân sách giúp chuyến đi thoải mái hơn.|Making a budget makes the trip less stressful.|“Making a budget” làm chủ ngữ; “less stressful” là bớt áp lực.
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
