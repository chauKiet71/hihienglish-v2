import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-20-15": '''
Hãy viết ba điều bạn thích.|Write three things you like.|“Three things” là ba điều; “you like” bổ nghĩa cho chúng.
Tôi thích táo, âm nhạc và bóng đá.|I like apples, music, and football.|“Like” đứng trước danh sách những thứ mình thích.
Hãy viết hai điều bạn không thích.|Write two things you don't like.|“Don't like” diễn tả không thích; “two things” là hai điều.
Tôi không thích mưa hoặc tiếng ồn.|I don't like rain or noise.|Trong câu phủ định, “or” nối hai điều không thích.
Sở thích đầu tiên của bạn là gì?|What is your first hobby?|“First” chỉ mục đầu tiên trong danh sách; “what” hỏi đó là gì.
Sở thích đầu tiên của tôi là vẽ.|My first hobby is drawing.|“Is” nối chủ ngữ với tên sở thích; “drawing” là vẽ.
Bạn cũng thích đọc sách à?|Do you like reading too?|“Do you like” hỏi sở thích; “too” nghĩa là cũng.
Có, tôi đọc sách mỗi tối.|Yes, I read every evening.|“Every evening” chỉ thói quen lặp lại mỗi tối.
Bạn thích sách nào?|Which books do you like?|“Which books” hỏi về những cuốn sách cụ thể.
Tôi thích sách về động vật.|I like books about animals.|“About animals” nói nội dung của sách.
Bạn có thích chơi cờ không?|Do you like playing chess?|Sau “like” có thể dùng động từ thêm “-ing”.
Không, tôi thích chơi bài hơn.|No, I prefer playing cards.|“Prefer” diễn tả thích hơn; “playing cards” là chơi bài.
Hãy hỏi bạn bên cạnh về sở thích của họ.|Ask your partner about their hobbies.|“Ask ... about” là hỏi ai về một chủ đề.
Bạn làm gì vào cuối tuần?|What do you do on weekends?|“On weekends” hỏi về hoạt động thường làm cuối tuần.
Tôi thường đi bơi cùng anh trai.|I usually go swimming with my brother.|“Usually” chỉ tần suất; “go swimming” là đi bơi.
Anh trai bạn cũng thích bơi à?|Does your brother like swimming too?|“Does” dùng để hỏi về “your brother” số ít.
Có, anh ấy rất thích nước.|Yes, he loves the water.|“Loves” diễn tả rất thích; “he” thay cho anh trai.
Chúng ta đều thích bơi.|We both like swimming.|“Both” nhấn mạnh cả hai người cùng thích bơi.
Hãy thêm bơi vào danh sách của chúng ta.|Add swimming to our list.|“Add ... to” nghĩa là thêm vào danh sách.
Danh sách của chúng ta có bốn hoạt động.|Our list has four activities.|“Has” dùng với “our list” số ít để chỉ danh sách gồm bốn hoạt động.
''',
    "a2-01-01": '''
Tôi thường thức dậy lúc sáu giờ rưỡi.|I usually wake up at half past six.|“Usually” chỉ thói quen; “at” đứng trước giờ cụ thể.
Sau khi thức dậy, tôi uống một cốc nước.|After I wake up, I drink a glass of water.|“After” nối hai hành động theo thứ tự thời gian.
Tôi đánh răng trước khi ăn sáng.|I brush my teeth before breakfast.|“Before breakfast” cho biết việc đánh răng xảy ra trước bữa sáng.
Tôi ăn sáng cùng gia đình vào các ngày trong tuần.|I have breakfast with my family on weekdays.|“On weekdays” nghĩa là vào những ngày trong tuần.
Em gái tôi thường ăn sáng muộn hơn tôi.|My younger sister usually has breakfast later than I do.|“Later than” so sánh thời điểm; “has breakfast” là ăn sáng.
Chúng tôi rời nhà lúc bảy giờ mười lăm.|We leave home at seven fifteen.|“Leave home” là rời nhà; “at” đi với giờ cụ thể.
Tôi đi bộ đến trạm xe buýt gần nhà.|I walk to the bus stop near my house.|“Walk to” chỉ đi bộ đến nơi; “near” là gần.
Xe buýt đến đúng giờ vào hầu hết các buổi sáng.|The bus arrives on time most mornings.|“On time” là đúng giờ; “most mornings” chỉ phần lớn các buổi sáng.
Tôi bắt đầu học lúc tám giờ.|I start studying at eight o'clock.|“Start studying” là bắt đầu học; “at” chỉ thời điểm.
Tôi nghỉ ngắn sau hai tiết học.|I take a short break after two classes.|“Take a break” là nghỉ giải lao; “after” nêu thời điểm.
Buổi trưa, tôi ăn ở căng tin trường.|At noon, I eat in the school cafeteria.|“At noon” nghĩa là vào buổi trưa; “cafeteria” là căng tin.
Các lớp học kết thúc lúc bốn giờ chiều.|Classes finish at four in the afternoon.|“Finish” nghĩa là kết thúc; “in the afternoon” làm rõ buổi chiều.
Tôi đôi khi ghé thư viện trên đường về.|I sometimes stop by the library on my way home.|“Sometimes” chỉ đôi khi; “stop by” là ghé qua.
Về đến nhà, tôi làm bài tập trước bữa tối.|When I get home, I do my homework before dinner.|“When I get home” chỉ lúc về nhà; “before” chỉ thứ tự.
Gia đình tôi thường ăn tối lúc bảy giờ.|My family usually has dinner at seven.|“Has dinner” là ăn tối; “usually” chỉ thói quen.
Sau bữa tối, chúng tôi nói chuyện một lúc.|After dinner, we talk for a while.|“For a while” nghĩa là trong một lúc ngắn.
Tôi chuẩn bị cặp sách cho ngày hôm sau.|I prepare my schoolbag for the next day.|“For the next day” nêu mục đích chuẩn bị cặp.
Tôi đọc vài trang sách trước khi ngủ.|I read a few pages before I go to sleep.|“A few pages” là vài trang; “before” chỉ hành động trước lúc ngủ.
Tôi thường đi ngủ lúc mười giờ.|I usually go to bed at ten o'clock.|“Go to bed” nghĩa là đi ngủ; “at” đứng trước giờ.
Vào cuối tuần, lịch sinh hoạt của tôi thoải mái hơn.|On weekends, my routine is more relaxed.|“More relaxed” so sánh mức độ thoải mái; “routine” là lịch sinh hoạt.
''',
    "a2-01-02": '''
Ngày của bạn thường bắt đầu lúc mấy giờ?|What time does your day usually begin?|“What time” hỏi giờ; “does” đi với “your day” số ít.
Tôi thức dậy lúc sáu giờ vào các ngày đi học.|I wake up at six on school days.|“On school days” chỉ những ngày có lịch học.
Chuông báo thức của tôi reo lúc sáu giờ kém năm.|My alarm goes off at five to six.|“Goes off” dùng cho chuông báo thức reo; “five to six” là sáu giờ kém năm.
Tôi tắt chuông báo thức ngay.|I turn off my alarm right away.|“Turn off” là tắt thiết bị; “right away” nghĩa là ngay lập tức.
Tôi thường nằm thêm vài phút.|I usually stay in bed for a few more minutes.|“Stay in bed” là nằm trên giường; “a few more” là thêm vài phút.
Sau đó tôi mở rèm cửa.|Then I open the curtains.|“Then” báo hành động tiếp theo; “curtains” là rèm cửa.
Ánh nắng buổi sáng giúp tôi tỉnh táo.|The morning sunlight helps me wake up.|“Helps me wake up” diễn tả ánh sáng giúp tỉnh ngủ.
Tôi rửa mặt trước khi thay quần áo.|I wash my face before I get dressed.|“Get dressed” là thay hoặc mặc quần áo; “before” chỉ thứ tự.
Tôi mất khoảng mười phút để chuẩn bị.|It takes me about ten minutes to get ready.|Mẫu “It takes me ... to” nói thời gian cần để làm việc gì.
Bạn có tập thể dục vào buổi sáng không?|Do you exercise in the morning?|“Do you” mở câu hỏi thói quen; “in the morning” chỉ buổi sáng.
Tôi tập vài động tác giãn cơ sau khi thức dậy.|I do a few stretches after I wake up.|“Do stretches” nghĩa là tập giãn cơ; “after” chỉ thời điểm.
Tôi không chạy bộ trước bữa sáng.|I don't go running before breakfast.|“Don't” phủ định thói quen; “go running” là chạy bộ.
Mẹ tôi dậy sớm hơn tôi nửa tiếng.|My mother gets up half an hour earlier than I do.|“Earlier than” so sánh giờ dậy; “half an hour” là nửa tiếng.
Bố tôi thường pha cà phê lúc sáu giờ.|My father usually makes coffee at six.|“Makes coffee” nghĩa là pha cà phê; “at six” chỉ giờ.
Nhà bếp đã sáng đèn khi tôi bước vào.|The kitchen light is already on when I walk in.|“Already on” diễn tả đèn đã bật; “when” nêu thời điểm.
Tôi ăn sáng lúc sáu giờ bốn mươi lăm.|I have breakfast at six forty-five.|“Have breakfast” là ăn sáng; giờ được đọc “six forty-five”.
Tôi có đủ thời gian nếu dậy đúng giờ.|I have enough time if I get up on time.|“If” nêu điều kiện; “on time” là đúng giờ.
Nếu ngủ quên, tôi phải chuẩn bị vội.|If I oversleep, I have to get ready quickly.|“Oversleep” là ngủ quên; “have to” diễn tả sự cần thiết.
Tôi đặt báo thức sớm hơn vào sáng thứ Hai.|I set my alarm earlier on Monday mornings.|“Set my alarm” là đặt báo thức; “earlier” nghĩa là sớm hơn.
Bắt đầu ngày mới đúng giờ giúp tôi bớt căng thẳng.|Starting the day on time helps me feel less stressed.|Cụm “Starting the day” làm chủ ngữ; “less stressed” là bớt căng thẳng.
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
