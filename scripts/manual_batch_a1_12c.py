import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-12-06": '''
Đây là cô giáo của tôi.|This is my teacher.|“This is” dùng để giới thiệu người; “my” chỉ mối quan hệ.
Cô ấy tên là cô Lan.|Her name is Ms. Lan.|“Her name is” giới thiệu tên; “Ms.” là cách gọi lịch sự.
Cô Lan dạy tiếng Anh.|Ms. Lan teaches English.|“Teaches” đi với chủ ngữ số ít; “English” viết hoa.
Cô ấy rất tốt bụng.|She is very kind.|“Very” nhấn mạnh tính từ “kind”, tốt bụng.
Cô ấy nói chậm trong lớp.|She speaks slowly in class.|“Slowly” bổ nghĩa cho cách nói; “speaks” đi với “she”.
Chúng tôi hiểu bài học của cô.|We understand her lessons.|“Her” chỉ bài học của cô; “lessons” là số nhiều.
Thầy dạy Toán của tôi tên là thầy Minh.|My math teacher is Mr. Minh.|“Math teacher” là thầy dạy Toán; “Mr.” là cách gọi lịch sự.
Thầy ấy thích đặt câu hỏi.|He likes asking questions.|“Likes asking” nói điều thầy thường thích làm.
Thầy ấy viết lên bảng.|He writes on the board.|“Writes” đi với chủ ngữ số ít; “on the board” là lên bảng.
Chúng tôi trả lời các câu hỏi của thầy.|We answer his questions.|“His” chỉ các câu hỏi của thầy; “answer” là trả lời.
Cô dạy Mĩ thuật của chúng tôi vẽ rất đẹp.|Our art teacher draws very well.|“Well” là trạng từ bổ nghĩa cho “draws”.
Cô ấy cho chúng tôi xem tranh.|She shows us pictures.|“Shows us” nghĩa là cho chúng tôi xem; “pictures” là tranh.
Thầy dạy Thể dục của tôi rất vui vẻ.|My PE teacher is cheerful.|“Cheerful” tả tính cách vui vẻ; “PE” là Thể dục.
Thầy ấy dạy chúng tôi chơi bóng.|He teaches us to play ball games.|“Teaches us to” nghĩa là dạy chúng tôi làm gì.
Giáo viên chủ nhiệm của bạn là ai?|Who is your homeroom teacher?|“Who” hỏi người; “homeroom teacher” là giáo viên chủ nhiệm.
Giáo viên chủ nhiệm của tôi là cô Hương.|My homeroom teacher is Ms. Huong.|“Is” nối chức danh với tên cô giáo.
Cô ấy dạy lớp 5A.|She teaches class 5A.|“Teaches” đi với “she”; “class 5A” là lớp được dạy.
Cô ấy giúp chúng tôi khi cần.|She helps us when we need it.|“Helps” đi với “she”; “when” chỉ lúc cần giúp đỡ.
Tôi chào giáo viên mỗi buổi sáng.|I greet my teachers every morning.|“Every morning” chỉ thói quen; “teachers” là các thầy cô.
Tôi rất quý các thầy cô của mình.|I like my teachers very much.|“Very much” tăng mức độ của “like”.
''',
    "a1-12-07": '''
Đây là thời khóa biểu của tôi.|This is my timetable.|“Timetable” là thời khóa biểu; “my” chỉ sở hữu.
Tôi có năm tiết học vào thứ Hai.|I have five classes on Monday.|“On Monday” chỉ ngày trong tuần; “five classes” là năm tiết.
Tiết đầu tiên là môn Toán.|The first class is math.|“First” là thứ nhất; “is” nối tiết với môn học.
Sau đó chúng tôi học tiếng Anh.|Then we have English.|“Then” chỉ thứ tự tiếp theo trong thời khóa biểu.
Tiết Khoa học bắt đầu lúc chín giờ.|Science starts at nine.|“At nine” chỉ giờ; “starts” đi với môn số ít.
Chúng tôi nghỉ giải lao lúc mười giờ.|We have a break at ten.|“Have a break” là nghỉ giải lao; “at ten” chỉ giờ.
Sau giờ nghỉ, chúng tôi học Lịch sử.|After the break, we have history.|“After the break” chỉ thứ tự thời gian.
Tiết cuối là môn Mĩ thuật.|The last class is art.|“Last” nghĩa là cuối cùng; “art” là môn Mĩ thuật.
Thứ Ba tôi có tiết Thể dục.|I have PE on Tuesday.|“On Tuesday” chỉ ngày học; “PE” là Thể dục.
Tôi mang giày thể thao vào ngày đó.|I wear sneakers that day.|“That day” chỉ thứ Ba vừa nhắc; “wear” là mang trên người.
Thứ Tư chúng tôi học Âm nhạc.|We have music on Wednesday.|Giới từ “on” đứng trước thứ trong tuần.
Lớp tôi hát trong tiết Âm nhạc.|My class sings in music class.|“Sings” đi với “my class” số ít; “in” chỉ trong giờ học.
Thứ Năm tôi học Tin học.|I have computer science on Thursday.|“Computer science” là môn Tin học; “on” đứng trước thứ.
Chúng tôi dùng máy tính trong tiết đó.|We use computers in that class.|“That class” chỉ tiết Tin học đã nói.
Thứ Sáu có hai tiết tiếng Anh.|There are two English classes on Friday.|“There are” đi với “two classes” số nhiều.
Tôi thích lịch học thứ Sáu.|I like my Friday schedule.|“Friday schedule” là lịch học thứ Sáu.
Bạn có môn gì vào ngày mai?|What subjects do you have tomorrow?|“What subjects” hỏi những môn học; “tomorrow” là ngày mai.
Ngày mai tôi có Toán và Địa lý.|Tomorrow I have math and geography.|“And” nối hai môn học trong danh sách.
Tôi xem thời khóa biểu mỗi tối.|I check my timetable every evening.|“Every evening” chỉ thói quen hằng tối.
Nhờ vậy tôi biết cần mang sách nào.|That way, I know which books to bring.|“Which books to bring” nghĩa là những sách cần mang.
''',
    "a1-12-08": '''
Hôm nay chúng ta có bài tập về nhà không?|Do we have homework today?|“Do we have” hỏi có hay không; “homework” không đếm được.
Có, chúng ta có bài tập Toán.|Yes, we have math homework.|“Math homework” chỉ bài tập môn Toán; không dùng “a”.
Bài tập ở trang nào?|What page is the homework on?|Giới từ “on” chỉ bài tập ở trang sách nào.
Bài tập ở trang mười hai.|It's on page twelve.|“It's” thay cho bài tập; “on page twelve” chỉ trang.
Chúng ta cần làm bao nhiêu câu?|How many questions do we need to do?|“How many” hỏi số câu đếm được; “need to do” là cần làm.
Chúng ta cần làm năm câu.|We need to do five questions.|“Five questions” là năm câu; “need to” chỉ yêu cầu.
Bạn đã làm bài tập chưa?|Have you done your homework yet?|“Have you done” hỏi việc đã hoàn thành chưa; “yet” dùng trong câu hỏi.
Tôi đã làm xong bài tập tiếng Anh.|I've finished my English homework.|“I've finished” cho biết đã hoàn thành.
Tôi chưa làm bài tập Khoa học.|I haven't done my science homework yet.|“Haven't done ... yet” nghĩa là đến giờ vẫn chưa làm.
Bài tập này khó không?|Is this homework difficult?|Đảo “is” để hỏi đặc điểm; “difficult” là khó.
Nó hơi khó đối với tôi.|It's a little difficult for me.|“A little” giảm mức độ; “for me” nêu cảm nhận cá nhân.
Bạn có thể giúp tôi giải câu này không?|Can you help me with this question?|“Help me with” là giúp tôi làm việc gì.
Được, chúng ta cùng đọc đề bài.|Sure, let's read the question together.|“Let's” rủ cùng làm; “together” là cùng nhau.
Giáo viên giao bài tập khi nào?|When did the teacher give us the homework?|“When” hỏi thời điểm; “did” dùng cho quá khứ.
Cô ấy giao bài tập sáng nay.|She gave us the homework this morning.|“Gave” là quá khứ của “give”; “this morning” là sáng nay.
Hạn nộp bài tập là khi nào?|When is the homework due?|“Due” nói thời hạn phải nộp bài.
Chúng ta phải nộp vào thứ Sáu.|We have to hand it in on Friday.|“Have to” chỉ bắt buộc; “hand it in” là nộp bài.
Tôi sẽ làm bài tập sau bữa tối.|I'll do my homework after dinner.|“I'll” nói kế hoạch; “after dinner” chỉ thời gian.
Đừng quên mang vở bài tập.|Don't forget to bring your workbook.|“Don't forget to” nhắc nhớ; “workbook” là vở bài tập.
Tôi sẽ kiểm tra lại đáp án.|I'll check my answers again.|“Check” là kiểm tra; “again” là lần nữa.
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
    path = Path(__file__).resolve().parents[1] / "content" / "lessons" / "a1" / f"{lesson_id}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(lesson_id, len(rows))
