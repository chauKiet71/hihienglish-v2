import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-05-15": '''
Tôi muốn gửi bưu thiếp cho cô giáo từ chuyến đi.|I want to send my teacher a postcard from my trip.|“Send someone a postcard” là gửi bưu thiếp cho ai.
Tôi sẽ kể một điều thú vị đã học được.|I'll share something interesting I learned.|“Something interesting” là điều thú vị; “I learned” bổ nghĩa cho nó.
Chúng tôi đã đến thăm một xưởng dệt nhỏ.|We visited a small weaving workshop.|“Visited” là đã thăm; “weaving workshop” là xưởng dệt.
Ở đó tôi thấy người ta làm vải bằng tay.|There, I saw people making cloth by hand.|“Saw people making” là thấy người đang làm; “by hand” là bằng tay.
Người hướng dẫn cho tôi xem những sợi chỉ nhiều màu.|The guide showed me threads in many colors.|“Showed me” là cho tôi xem; “threads” là sợi chỉ.
Tôi học cách chọn màu cho một mẫu đơn giản.|I learned how to choose colors for a simple pattern.|“Learned how to” là học cách làm; “pattern” là hoa văn.
Tôi thử dệt vài hàng đầu tiên.|I tried weaving the first few rows.|“Tried weaving” là thử làm; “first few rows” là vài hàng đầu.
Việc đó khó hơn tôi nghĩ.|It was harder than I expected.|“Harder than” so sánh độ khó; “expected” là đã nghĩ.
Tôi phải làm chậm để các sợi chỉ đều nhau.|I had to work slowly to keep the threads even.|“Had to” là phải; “to keep” nêu mục đích.
Người hướng dẫn đã giúp tôi sửa một lỗi nhỏ.|The guide helped me fix a small mistake.|“Helped me fix” là giúp sửa; “mistake” là lỗi.
Tôi hiểu vì sao một chiếc khăn cần nhiều thời gian.|I understood why a scarf takes so long to make.|“Why” dẫn lý do; “takes so long” là mất nhiều thời gian.
Tối đó tôi viết bưu thiếp cho cô giáo.|That evening, I wrote a postcard to my teacher.|“Wrote ... to” là viết gửi cho; “that evening” là tối ấy.
Tôi mở đầu bằng lời chào và tên nơi đến.|I started with a greeting and the name of the place.|“Started with” là bắt đầu bằng; “greeting” là lời chào.
Tôi kể cho cô về hoa văn nhỏ mình đã thử dệt.|I told her about the small pattern I tried to weave.|“Told her about” là kể cho cô về; “tried to weave” là đã thử dệt.
Tôi cũng viết về điều đã học được.|I also wrote about what I learned.|“Wrote about” là viết về; “also” là cũng.
Tôi cảm ơn cô vì đã gợi ý tìm hiểu nghề thủ công.|I thanked her for suggesting I learn about crafts.|“Thanked ... for” là cảm ơn vì; “crafts” là nghề thủ công.
Tôi chọn một tấm bưu thiếp có hình hoa văn.|I chose a postcard with a pattern on it.|“With ... on it” là có hoa văn trên tấm bưu thiếp.
Tôi ghi địa chỉ của cô thật cẩn thận.|I wrote her address carefully.|“Carefully” là cẩn thận; “address” là địa chỉ.
Sáng hôm sau, tôi gửi bưu thiếp ở bưu điện.|The next morning, I mailed the postcard at the post office.|“Mailed” là gửi qua bưu điện; “at” chỉ nơi.
Tôi hy vọng cô sẽ thích câu chuyện nhỏ này.|I hope she'll enjoy this little story.|“Hope” là hy vọng; “she'll enjoy” dự đoán cảm nhận.
''',
    "a2-06-01": '''
Xin lỗi, tôi có thể hỏi đường không?|Excuse me, could I ask for directions?|“Excuse me” mở lời lịch sự; “ask for directions” là hỏi đường.
Tôi muốn đến bưu điện gần đây.|I'd like to go to the nearby post office.|“I'd like to” là muốn; “nearby” nghĩa là gần đây.
Từ đây đến bưu điện đi như thế nào?|How do I get to the post office from here?|“How do I get to” hỏi cách đến; “from here” là từ đây.
Bạn có biết bưu điện nằm ở đâu không?|Do you know where the post office is?|Câu hỏi gián tiếp dùng trật tự “where ... is”.
Bưu điện ở phía bên kia công viên.|The post office is on the other side of the park.|“On the other side of” nghĩa là ở phía bên kia.
Tôi có thể đi bộ đến đó không?|Can I walk there?|“Can I” hỏi khả năng; “walk there” là đi bộ đến đó.
Có, chỉ mất khoảng mười phút.|Yes, it only takes about ten minutes.|“It takes” nói thời gian cần; “about” là khoảng.
Tôi nên đi theo đường nào?|Which road should I take?|“Which road” hỏi chọn đường; “should I take” là nên đi.
Hãy đi theo đường lớn này.|Take this main road.|“Take” trong chỉ đường nghĩa là đi theo; “main road” là đường lớn.
Có trạm xe buýt nào gần bưu điện không?|Is there a bus stop near the post office?|“Is there” hỏi có nơi nào; “near” là gần.
Có một trạm ngay trước tòa nhà.|There's one right in front of the building.|“One” thay cho trạm xe; “in front of” là phía trước.
Tôi muốn đến bảo tàng từ bưu điện.|I want to go to the museum from the post office.|“From ... to” xác định điểm đầu và điểm đến.
Bảo tàng có xa không?|Is the museum far away?|“Far away” nghĩa là ở xa.
Không, nó cách đó chỉ hai dãy nhà.|No, it's only two blocks away.|“Two blocks away” là cách hai dãy nhà.
Bạn có thể chỉ vị trí của nó trên bản đồ không?|Could you show me where it is on the map?|“Could you” nhờ lịch sự; “where it is” hỏi vị trí của nơi đó.
Đây là bưu điện, còn kia là bảo tàng.|Here's the post office, and there's the museum.|“Here's” và “there's” dùng để chỉ hai vị trí.
Tôi đã hiểu đường đi rồi.|I understand the way now.|“Now” cho biết đã hiểu sau khi nghe chỉ dẫn.
Cảm ơn bạn đã giúp tôi.|Thank you for helping me.|Sau “thank you for” dùng động từ thêm “-ing”.
Không có gì, chúc bạn đi đường thuận lợi.|You're welcome. Have a good trip.|“You're welcome” đáp lời cảm ơn; “have a good trip” là lời chúc.
Nếu lạc, tôi sẽ xem lại bản đồ.|If I get lost, I'll check the map again.|“If” nêu tình huống; “get lost” là bị lạc.
''',
    "a2-06-02": '''
Hãy đi thẳng đến ngã tư đầu tiên.|Go straight to the first intersection.|“Go straight” là đi thẳng; “intersection” là ngã tư.
Sau đó rẽ trái vào đường Hoa.|Then turn left onto Hoa Street.|“Then” chỉ bước tiếp theo; “turn left onto” là rẽ trái vào đường.
Đi tiếp khoảng hai trăm mét.|Keep going for about two hundred meters.|“Keep going” là đi tiếp; “about” chỉ ước lượng.
Bạn sẽ thấy một hiệu thuốc bên phải.|You'll see a pharmacy on your right.|“On your right” là ở bên phải người đi.
Rẽ phải ngay sau hiệu thuốc.|Turn right just after the pharmacy.|“Just after” xác định chỗ rẽ ngay sau mốc.
Đi thẳng thêm một dãy nhà.|Go straight for one more block.|“One more block” là thêm một dãy nhà.
Thư viện nằm ở cuối đường.|The library is at the end of the street.|“At the end of” nghĩa là ở cuối đường.
Đừng rẽ ở con phố đầu tiên.|Don't turn at the first street.|“Don't turn” là chỉ dẫn phủ định.
Bạn cần rẽ ở con phố thứ hai.|You need to turn at the second street.|“Need to” chỉ việc cần làm; “second” là thứ hai.
Đi qua cây cầu nhỏ rồi rẽ trái.|Cross the small bridge and then turn left.|“Cross” là băng qua; “then” chỉ thứ tự.
Công viên ở phía bên trái bạn.|The park is on your left.|“On your left” là ở phía bên trái.
Đi thẳng cho đến khi thấy đèn giao thông.|Go straight until you see the traffic lights.|“Until” chỉ điểm dừng của việc đi thẳng.
Tại đèn giao thông, hãy rẽ phải.|Turn right at the traffic lights.|“At” chỉ vị trí rẽ; “turn right” là rẽ phải.
Đi theo con đường này đến bùng binh.|Follow this road to the roundabout.|“Follow this road” là đi theo đường; “roundabout” là bùng binh.
Ở bùng binh, chọn lối ra đầu tiên.|At the roundabout, take the first exit.|“Take the first exit” là đi theo lối ra đầu tiên.
Đi qua trường học rồi rẽ vào ngõ nhỏ.|Go past the school and turn into the small lane.|“Go past” là đi qua; “turn into” là rẽ vào.
Quán cà phê ở ngay góc đường.|The café is right on the corner.|“On the corner” là ở góc đường.
Nếu thấy ngân hàng, bạn đã đi quá xa.|If you see the bank, you've gone too far.|“If” nêu dấu hiệu; “too far” là quá xa.
Hãy quay lại và rẽ ở ngã rẽ trước đó.|Go back and turn at the previous junction.|“Go back” là quay lại; “previous junction” là ngã rẽ trước.
Đi thẳng một lần nữa, bạn sẽ thấy lối vào.|Go straight once more, and you'll see the entrance.|“Once more” là thêm một lần; “entrance” là lối vào.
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
