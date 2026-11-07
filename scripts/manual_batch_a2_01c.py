import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-01-09": '''
Hôm nay là một ngày rất vui.|Today was a very enjoyable day.|“Was” kể về ngày đã qua; “enjoyable” nghĩa là thú vị, vui.
Tôi thức dậy sớm vì có chuyến đi dã ngoại.|I woke up early because we had a picnic.|“Because” nêu lý do thức dậy sớm; “woke” là quá khứ.
Trước khi ra khỏi nhà, tôi chuẩn bị ít trái cây.|Before leaving home, I packed some fruit.|“Before leaving” chỉ thứ tự; “packed” là đã chuẩn bị để mang đi.
Tôi gặp các bạn ở cổng trường.|I met my friends at the school gate.|“Met” là quá khứ của “meet”; “at” chỉ địa điểm gặp.
Chúng tôi lên xe buýt lúc tám giờ.|We got on the bus at eight.|“Got on” nghĩa là lên xe; “at eight” chỉ giờ.
Đường đến công viên mất khoảng nửa tiếng.|The trip to the park took about half an hour.|“Took” diễn tả khoảng thời gian chuyến đi cần.
Khi đến nơi, trời có nắng nhẹ.|When we arrived, it was sunny.|“When” nối thời điểm đến và tình trạng thời tiết.
Chúng tôi tìm một chỗ ngồi dưới cây.|We found a place to sit under a tree.|“Found” là đã tìm thấy; “to sit” nêu mục đích của chỗ ngồi.
Lan trải tấm khăn lên cỏ.|Lan spread a blanket on the grass.|“Spread” ở quá khứ không đổi dạng; “on the grass” là trên cỏ.
Tôi chia táo cho mọi người.|I shared the apples with everyone.|“Shared ... with” nghĩa là chia sẻ với ai.
Sau đó chúng tôi chơi cầu lông.|After that, we played badminton.|“After that” chỉ việc tiếp theo; “played” là quá khứ.
Tôi chưa chơi giỏi nhưng đã rất cố gắng.|I didn't play well, but I tried hard.|“Didn't” phủ định quá khứ; “but” nối hai ý tương phản.
Đến trưa, chúng tôi ăn bánh mì và uống nước.|At noon, we ate sandwiches and drank water.|“Ate” và “drank” là dạng quá khứ của “eat” và “drink”.
Tôi chụp vài bức ảnh bên hồ.|I took a few photos by the lake.|“Took photos” nghĩa là đã chụp ảnh; “by” là bên cạnh.
Một con vịt bơi rất gần chúng tôi.|A duck swam very close to us.|“Swam” là quá khứ của “swim”; “close to” là gần.
Buổi chiều, chúng tôi dọn rác trước khi rời đi.|In the afternoon, we picked up litter before we left.|“Picked up litter” là nhặt rác; “before” chỉ thứ tự.
Tôi về nhà lúc năm giờ với đôi chân mỏi.|I got home at five with tired legs.|“Got home” là về đến nhà; “with tired legs” diễn tả trạng thái.
Tôi kể cho mẹ nghe về chuyến đi.|I told my mother about the trip.|“Told ... about” là kể cho ai nghe về việc gì.
Tôi viết những dòng này trước khi đi ngủ.|I am writing these lines before bed.|“Am writing” nói hành động đang diễn ra lúc viết nhật ký.
Tôi muốn nhớ ngày hôm nay thật lâu.|I want to remember this day for a long time.|“Want to remember” là muốn ghi nhớ; “for a long time” là lâu dài.
''',
    "a2-01-10": '''
Hôm qua là một trong những ngày bận nhất tuần này.|Yesterday was one of the busiest days this week.|“One of the busiest days” nghĩa là một trong những ngày bận nhất.
Tôi dậy sớm để ôn bài kiểm tra.|I got up early to study for a test.|“To study” nêu mục đích dậy sớm; “got up” là đã dậy.
Tôi đọc ghi chú trong hai mươi phút.|I read my notes for twenty minutes.|“For twenty minutes” chỉ khoảng thời gian ôn bài.
Sau bữa sáng, tôi đi bộ vội đến trường.|After breakfast, I hurried to school on foot.|“Hurried” nghĩa là vội; “on foot” là đi bộ.
Tôi làm bài kiểm tra đầu tiên lúc tám giờ.|I took my first test at eight.|“Took a test” là làm bài kiểm tra; “at eight” chỉ giờ.
Đề khó hơn tôi nghĩ.|The test was harder than I expected.|“Harder than” là khó hơn; “expected” là đã nghĩ trước.
Tôi kiểm tra lại đáp án trước khi nộp bài.|I checked my answers before handing in the test.|“Before handing in” là trước khi nộp bài.
Sau đó tôi tham gia một cuộc họp nhóm.|Then I joined a group meeting.|“Then” chỉ thứ tự; “joined” là đã tham gia.
Chúng tôi chia việc cho bài thuyết trình.|We divided the work for our presentation.|“Divided the work” là phân chia công việc.
Tôi nhận phần tìm hình minh họa.|I agreed to find pictures for it.|“Agreed to” là đồng ý làm; “pictures” là hình minh họa.
Giờ ăn trưa chỉ kéo dài nửa tiếng.|Lunch break lasted only half an hour.|“Lasted” diễn tả thời lượng; “only” nhấn mạnh ngắn.
Tôi ăn nhanh rồi đến thư viện.|I ate quickly and went to the library.|“Ate” và “went” kể hai việc liên tiếp đã xảy ra.
Ở đó tôi tìm được ba bức ảnh phù hợp.|There, I found three suitable pictures.|“There” chỉ thư viện; “suitable” nghĩa là phù hợp.
Buổi chiều, tôi có thêm hai tiết học.|In the afternoon, I had two more classes.|“Two more classes” là thêm hai tiết học.
Tôi hơi mệt nhưng vẫn chăm chú nghe giảng.|I was a little tired, but I still paid attention.|“But” nối ý tương phản; “paid attention” là chú ý.
Tan học, tôi ghé cửa hàng mua sữa.|After school, I stopped at a shop to buy milk.|“Stopped at” là ghé; “to buy” nêu mục đích.
Về nhà, tôi giúp mẹ nấu bữa tối.|At home, I helped my mother cook dinner.|“Helped ... cook” là giúp ai nấu ăn.
Tôi hoàn thành bài tập lúc chín giờ.|I finished my homework at nine.|“Finished” là hoàn thành; “at nine” chỉ thời điểm.
Cuối cùng tôi được nghỉ ngơi một chút.|At last, I had a little time to rest.|“At last” nghĩa là cuối cùng; “to rest” là để nghỉ.
Dù bận rộn, tôi thấy vui vì đã làm được nhiều việc.|Although I was busy, I felt good about everything I did.|“Although” nối hai ý đối lập; “everything I did” là mọi việc tôi đã làm.
''',
    "a2-01-11": '''
Bạn thường bắt đầu ngày mới lúc mấy giờ?|What time do you usually start your day?|“What time” hỏi giờ; “usually” hỏi thói quen.
Tôi thường dậy lúc sáu giờ mười lăm.|I usually get up at six fifteen.|“At” đứng trước giờ; “get up” là ra khỏi giường.
Bạn có ăn sáng ngay không?|Do you have breakfast right away?|“Do you” mở câu hỏi thói quen; “right away” là ngay.
Không, tôi đánh răng trước.|No, I brush my teeth first.|“First” nghĩa là trước tiên; “brush my teeth” là đánh răng.
Sau đó bạn làm gì?|What do you do after that?|“After that” hỏi hành động tiếp theo.
Tôi mặc quần áo rồi ăn sáng.|I get dressed and then have breakfast.|“Then” nối việc kế tiếp; “get dressed” là mặc quần áo.
Bạn thường ăn gì vào buổi sáng?|What do you usually eat in the morning?|“What” hỏi món ăn; “in the morning” chỉ buổi sáng.
Tôi thường ăn trứng và bánh mì nướng.|I usually have eggs and toast.|“Have” cũng có nghĩa là ăn; “toast” là bánh mì nướng.
Bạn rời nhà lúc mấy giờ?|What time do you leave home?|“Leave home” là rời nhà; “what time” hỏi giờ.
Tôi rời nhà lúc bảy giờ kém mười.|I leave home at ten to seven.|“Ten to seven” là bảy giờ kém mười.
Bạn đi học bằng cách nào?|How do you get to school?|“How” hỏi phương tiện hoặc cách đi đến trường.
Tôi đi xe đạp vì trường khá gần.|I ride my bike because the school is quite close.|“Because” nêu lý do; “quite close” là khá gần.
Bạn mất bao lâu để đến đó?|How long does it take you to get there?|Mẫu “How long does it take” hỏi mất bao nhiêu thời gian.
Chỉ khoảng mười lăm phút.|Only about fifteen minutes.|“Only about” nghĩa là chỉ khoảng.
Giờ học đầu tiên bắt đầu lúc mấy giờ?|What time does your first class begin?|“Does” đi với “class” số ít; “begin” là bắt đầu.
Tiết đầu bắt đầu lúc bảy giờ ba mươi.|It begins at seven thirty.|“It” thay cho tiết đầu; “at” chỉ giờ.
Bạn có thời gian gặp bạn bè trước giờ học không?|Do you have time to see your friends before class?|“Have time to” diễn tả có thời gian làm việc gì.
Có, chúng tôi thường nói chuyện vài phút.|Yes, we usually talk for a few minutes.|“For a few minutes” chỉ khoảng thời gian trò chuyện.
Nghe như bạn có một buổi sáng khá bận.|It sounds like you have a busy morning.|“It sounds like” dùng để nhận xét từ điều vừa nghe.
Đúng vậy, nhưng tôi thích bắt đầu sớm.|Yes, but I like starting early.|“But” nối ý tương phản; “starting early” là bắt đầu sớm.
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
