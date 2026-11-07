import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-05-09": '''
Trong kỳ nghỉ, tôi học được nhiều điều mới.|During my holiday, I learned many new things.|“Learned” là đã học được; “during” chỉ trong kỳ nghỉ.
Tôi đến một làng làm gốm cùng gia đình.|I visited a pottery village with my family.|“Visited” là đã đến thăm; “pottery village” là làng làm gốm.
Người hướng dẫn chỉ chúng tôi cách nặn đất sét.|A guide showed us how to shape clay.|“Showed us how to” là chỉ cho cách làm.
Đất sét mềm nhưng khó giữ hình.|The clay was soft but hard to shape.|“But” nối hai đặc điểm; “hard to shape” là khó tạo hình.
Tôi học rằng phải thêm nước rất ít một.|I learned to add water a little at a time.|“A little at a time” nghĩa là mỗi lần chỉ thêm một ít.
Nếu thêm quá nhiều, đất sét sẽ quá ướt.|If you add too much, the clay gets too wet.|“If” nêu điều kiện; “too wet” là quá ướt.
Tôi thử làm một chiếc đĩa nhỏ.|I tried to make a small plate.|“Tried to make” là cố thử làm; “plate” là đĩa.
Chiếc đĩa đầu tiên của tôi không tròn.|My first plate wasn't round.|“Wasn't round” là không tròn; “first” là đầu tiên.
Người hướng dẫn bảo tôi thử lại chậm hơn.|The guide told me to try again more slowly.|“Told me to” là bảo tôi làm; “more slowly” là chậm hơn.
Lần thứ hai, tôi làm tốt hơn.|I did better the second time.|“Did better” là làm tốt hơn; “the second time” là lần thứ hai.
Tôi hiểu rằng luyện tập rất quan trọng.|I realized that practice is important.|“Realized” là nhận ra; “practice” là việc luyện tập.
Chúng tôi cũng xem người thợ làm một chiếc bình.|We also watched a worker make a vase.|“Watched someone do” là xem ai làm từ đầu đến cuối.
Người thợ có nhiều năm kinh nghiệm.|The worker had many years of experience.|“Many years of experience” là nhiều năm kinh nghiệm.
Tay của cô ấy di chuyển rất khéo.|Her hands moved very skillfully.|“Moved” là đã di chuyển; “skillfully” là khéo léo.
Tôi học tên của vài dụng cụ làm gốm.|I learned the names of some pottery tools.|“Names of” là tên của; “tools” là dụng cụ.
Sau đó tôi ghi những từ mới vào sổ.|Then I wrote the new words in my notebook.|“Then” chỉ việc tiếp theo; “wrote” là quá khứ của “write”.
Trước khi về, tôi cảm ơn người hướng dẫn.|Before leaving, I thanked the guide.|“Before leaving” chỉ thời điểm; “thanked” là đã cảm ơn.
Tôi hiểu rằng làm ra một món đồ cần nhiều công sức.|I learned that making one object takes a lot of work.|“Takes a lot of work” nghĩa là cần nhiều công sức.
Giờ tôi giữ chiếc đĩa của mình rất cẩn thận.|Now I take good care of my plate.|“Take good care of” là giữ gìn cẩn thận.
Kỳ nghỉ này dạy tôi biết kiên nhẫn hơn.|This holiday taught me to be more patient.|“Taught me to” là dạy tôi; “more patient” là kiên nhẫn hơn.
''',
    "a2-05-10": '''
Chào An, mình đang viết bưu thiếp từ Nha Trang.|Hi An, I'm writing this postcard from Nha Trang.|“Am writing” nói hành động lúc viết; “from” chỉ nơi gửi.
Mình đến đây cùng gia đình vào thứ Hai.|I arrived here with my family on Monday.|“Arrived” là đã đến; “on” đi với ngày.
Thời tiết rất ấm và có nắng.|The weather is warm and sunny.|“Is” mô tả thời tiết hiện tại nơi gửi bưu thiếp.
Khách sạn của mình ở gần biển.|Our hotel is near the sea.|“Near” chỉ vị trí gần; “our hotel” là khách sạn của cả nhà.
Mỗi sáng mình có thể nghe tiếng sóng.|I can hear the waves every morning.|“Can hear” là có thể nghe; “every morning” là mỗi sáng.
Hôm qua mình đi dạo trên bãi biển.|Yesterday I walked along the beach.|“Walked along” là đã đi dọc theo.
Mình tìm thấy một vỏ sò nhỏ.|I found a small shell.|“Found” là quá khứ của “find”; “shell” là vỏ sò.
Sau đó cả nhà đi thuyền ra đảo.|Then we took a boat to an island.|“Took a boat” là đi thuyền; “to” chỉ điểm đến.
Nước biển ở đó rất trong.|The sea there was very clear.|“Was” kể tình trạng đã thấy; “clear” là trong.
Mình chụp nhiều ảnh để cho bạn xem.|I took lots of photos to show you.|“To show you” nêu mục đích chụp ảnh.
Buổi trưa, chúng mình ăn cơm với cá.|For lunch, we had rice and fish.|“Had ... for lunch” là ăn món gì vào bữa trưa.
Món cá thơm và rất ngon.|The fish smelled great and tasted delicious.|“Smelled” nói mùi; “tasted” nói vị.
Chiều nay mình định đi thăm một khu chợ.|This afternoon, I plan to visit a market.|“Plan to” là dự định; “this afternoon” là chiều nay.
Mình muốn mua một món quà nhỏ cho bạn.|I want to buy a small gift for you.|“Want to buy” là muốn mua; “for you” chỉ người nhận.
Ngày mai mình sẽ về nhà bằng tàu.|Tomorrow we're going home by train.|“By train” chỉ phương tiện; “tomorrow” là ngày mai.
Mình rất muốn kể bạn nghe về chuyến đi.|I can't wait to tell you about the trip.|“Can't wait to” diễn tả rất mong được làm gì.
Mình hy vọng bạn cũng đang có tuần vui.|I hope you're having a good week too.|“Hope” là hy vọng; “too” là cũng.
Hãy giữ tấm bưu thiếp này làm kỷ niệm.|Please keep this postcard as a souvenir.|“Keep ... as a souvenir” nghĩa là giữ làm kỷ niệm.
Hẹn gặp bạn tuần tới nhé.|See you next week.|“See you” là lời chào hẹn gặp; “next week” là tuần sau.
Mình sẽ kể bạn nghe thêm khi gặp nhau.|I'll tell you more when we meet.|“When we meet” chỉ lúc gặp; “tell you more” là kể thêm.
''',
    "a2-05-11": '''
Kỳ nghỉ vừa rồi bạn đã đi đâu?|Where did you go on your last holiday?|“Where did you go” hỏi nơi đến trong quá khứ.
Tôi đến Quy Nhơn cùng gia đình.|I went to Quy Nhon with my family.|“Went to” là đã đi đến; “with” chỉ người đi cùng.
Bạn đi đến đó bằng cách nào?|How did you get there?|“How did you get there” hỏi phương tiện di chuyển.
Chúng tôi đi bằng máy bay.|We went by plane.|“By plane” chỉ phương tiện; không dùng mạo từ sau “by”.
Chuyến bay mất bao lâu?|How long was the flight?|“How long” hỏi thời lượng; “flight” là chuyến bay.
Khoảng một tiếng rưỡi.|About an hour and a half.|“An hour and a half” là một tiếng rưỡi.
Từ sân bay, bạn đến khách sạn bằng gì?|How did you get from the airport to the hotel?|“From ... to” chỉ lộ trình; “how” hỏi cách đi.
Chúng tôi đi taxi vì có nhiều hành lý.|We took a taxi because we had a lot of luggage.|“Because” nêu lý do; “luggage” là hành lý.
Bạn ở Quy Nhơn mấy ngày?|How many days did you stay in Quy Nhon?|“How many days” hỏi số ngày; “did ... stay” là đã ở.
Chúng tôi ở đó bốn ngày.|We stayed there for four days.|“For four days” chỉ thời gian ở lại.
Bạn đi quanh thành phố bằng cách nào?|How did you get around the city?|“Get around” nghĩa là đi lại trong một khu vực.
Chúng tôi thường đi bộ ở khu gần biển.|We usually walked around the area near the beach.|“Usually walked” nói thói quen trong kỳ nghỉ đã qua.
Khi đi xa hơn, chúng tôi dùng xe buýt.|When we went farther, we took the bus.|“When” nêu trường hợp; “took the bus” là đi xe buýt.
Xe buýt có dễ tìm không?|Was it easy to find a bus?|“Was it easy to” hỏi việc đó có dễ không.
Có, trạm xe ở gần khách sạn.|Yes, the bus stop was near our hotel.|“Near” chỉ vị trí; “was” kể điều trong kỳ nghỉ.
Bạn có đi thuyền trong chuyến đi không?|Did you take a boat trip?|“Did you” hỏi việc quá khứ; “boat trip” là chuyến đi thuyền.
Có, chúng tôi đi thuyền đến một bãi biển nhỏ.|Yes, we took a boat to a small beach.|“Took a boat to” là đi thuyền đến nơi nào.
Chuyến đi thuyền có vui không?|Did you enjoy the boat trip?|“Did you enjoy” hỏi cảm nhận về trải nghiệm đã qua.
Rất vui, tôi rất thích ngắm bờ biển từ thuyền.|Yes, I loved seeing the coast from the boat.|“Loved seeing” là rất thích ngắm; “coast” là bờ biển.
Tôi muốn thử chuyến đi như thế vào năm sau.|I'd like to try a trip like that next year.|“I'd like to” diễn tả mong muốn; “like that” là như thế.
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
