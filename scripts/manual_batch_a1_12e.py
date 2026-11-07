import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-12-12": '''
Hãy đọc tấm thẻ của An.|Read An's card.|“An's” chỉ tấm thẻ thuộc về An; “read” là đọc.
Tấm thẻ ghi: “Tôi học lớp 5A.”|The card says, “I'm in class 5A.”|“Says” dẫn nội dung viết trên thẻ; “in class” chỉ lớp đang học.
An học lớp nào?|Which class is An in?|“Which class” hỏi tên lớp; giới từ “in” ở cuối câu hỏi tự nhiên.
An học lớp 5A.|An is in class 5A.|“Is in class 5A” nói An đang học lớp 5A.
Hãy xem thời khóa biểu của An.|Look at An's timetable.|“Look at” là xem; “timetable” là thời khóa biểu.
Tiết đầu bắt đầu lúc bảy giờ rưỡi.|The first class starts at seven thirty.|“Starts” đi với “the first class” số ít.
Tiết đầu bắt đầu lúc mấy giờ?|What time does the first class start?|Sau “does”, động từ chính giữ dạng “start”.
Lớp 5A bắt đầu lúc bảy giờ ba mươi.|Class 5A starts at seven thirty.|“At” chỉ giờ cụ thể; “seven thirty” là bảy giờ ba mươi.
Hãy đọc bảng thông tin của Bình.|Read Binh's information chart.|“Information chart” là bảng thông tin; “Binh's” chỉ của Bình.
Bình học lớp 4B.|Binh is in class 4B.|“In class 4B” nêu lớp cụ thể.
Bình có học lớp 5A không?|Is Binh in class 5A?|Đảo “is” lên đầu để hỏi về lớp đang học.
Không, Bình học lớp 4B.|No, Binh is in class 4B.|“No” phủ định; phần sau nêu thông tin đúng.
Lớp của Bình bắt đầu lúc tám giờ.|Binh's class starts at eight.|“Starts” đi với “class” số ít; “at eight” chỉ giờ.
Hãy chọn giờ bắt đầu của lớp Bình.|Choose the start time for Binh's class.|“Start time” là giờ bắt đầu; “for” chỉ lớp được hỏi.
Đáp án đúng là tám giờ.|The correct answer is eight o'clock.|“Correct answer” là đáp án đúng; “eight o'clock” là tám giờ đúng.
Trong bảng có hai lớp.|There are two classes in the chart.|“There are” đi với “two classes” số nhiều.
Lớp 4B bắt đầu muộn hơn lớp 5A.|Class 4B starts later than class 5A.|“Later than” là muộn hơn khi so hai lớp.
Lớp 5A bắt đầu sớm hơn.|Class 5A starts earlier.|“Earlier” là sớm hơn; “starts” đi với tên lớp số ít.
Hãy viết lớp và giờ học của An.|Write An's class and start time.|“Start time” là giờ bắt đầu; “and” nối hai thông tin.
An học lớp 5A và bắt đầu lúc bảy rưỡi.|An is in class 5A, and classes start at seven thirty.|“And” nối hai thông tin; “classes” số nhiều đi với “start”.
''',
    "a1-12-13": '''
Môn học yêu thích của bạn là gì?|What's your favorite subject?|“Favorite subject” là môn học thích nhất.
Tôi thích môn Khoa học nhất.|I like science best.|“Best” nhấn mạnh mức độ thích nhất.
Vì sao bạn thích môn đó?|Why do you like it?|“Why” hỏi lý do; “it” thay cho môn Khoa học.
Vì tôi thích làm thí nghiệm.|Because I like doing experiments.|“Because” đưa ra lý do; “like doing” nêu sở thích.
Ai dạy môn Khoa học?|Who teaches science?|“Who” hỏi người; “teaches” dùng với người dạy số ít.
Cô Hương dạy môn Khoa học.|Ms. Huong teaches science.|“Teaches” đi với chủ ngữ số ít.
Cô ấy là người như thế nào?|What is she like?|“What is she like?” hỏi tính cách hoặc đặc điểm.
Cô ấy kiên nhẫn và vui vẻ.|She's patient and cheerful.|“And” nối hai tính từ; “patient” là kiên nhẫn.
Còn môn yêu thích của bạn là gì?|And what's your favorite subject?|“And” chuyển câu hỏi sang người đối thoại.
Tôi thích môn Mĩ thuật nhất.|I like art best.|“Best” nói mức độ yêu thích cao nhất.
Bạn làm gì trong giờ Mĩ thuật?|What do you do in art class?|“What do you do” hỏi hoạt động thường làm.
Tôi vẽ tranh và tô màu.|I draw pictures and color them.|“Them” thay cho các bức tranh; “and” nối hai hành động.
Ai là giáo viên Mĩ thuật của bạn?|Who is your art teacher?|“Who” hỏi danh tính giáo viên.
Thầy giáo của tôi là thầy Nam.|My teacher is Mr. Nam.|“My teacher is” dùng để giới thiệu tên thầy.
Thầy ấy có tốt bụng không?|Is he kind?|Đảo “is” lên đầu để hỏi tính cách; “kind” là tốt bụng.
Có, thầy luôn giúp học sinh.|Yes, he always helps his students.|“Always” chỉ tần suất; “helps” đi với “he”.
Bạn có thích môn Toán không?|Do you like math?|“Do you like” hỏi sở thích đối với môn học.
Có, nhưng môn Mĩ thuật là môn tôi thích nhất.|Yes, but art is my favorite.|“But” nêu sự khác biệt; “my favorite” thay cho môn thích nhất.
Giáo viên Toán của bạn tên là gì?|What is your math teacher's name?|“Teacher's name” dùng sở hữu cách để hỏi tên.
Thầy ấy tên là thầy Minh.|His name is Mr. Minh.|“His name is” giới thiệu tên của thầy giáo.
''',
    "a1-12-14": '''
Hãy viết lịch học ngày thứ Hai.|Write your Monday schedule.|“Monday schedule” là thời khóa biểu thứ Hai.
Thứ Hai tôi có tiết Toán lúc tám giờ.|I have math at eight on Monday.|“At eight” chỉ giờ; “on Monday” chỉ ngày.
Tiết tiếng Anh bắt đầu lúc chín giờ.|English class starts at nine.|“Starts” đi với “class” số ít.
Sau giờ nghỉ, tôi học Khoa học.|After the break, I have science.|“After the break” chỉ thứ tự thời gian.
Tiết cuối là môn Mĩ thuật.|The last class is art.|“Last” là cuối cùng; “art” là môn Mĩ thuật.
Hãy viết một câu hỏi về bài tập.|Write a question about homework.|“About homework” nêu chủ đề câu hỏi.
Hôm nay chúng ta có bài tập về nhà không?|Do we have homework today?|“Homework” không đếm được; “do we have” hỏi có hay không.
Có, chúng ta có bài tập tiếng Anh.|Yes, we have English homework.|“English homework” là bài tập môn tiếng Anh.
Giáo viên giao mấy câu hỏi?|How many questions did the teacher give us?|“How many” hỏi số lượng; “did” chỉ quá khứ.
Cô ấy giao bốn câu hỏi.|She gave us four questions.|“Gave” là quá khứ của “give”; “four questions” là bốn câu.
Hãy ghi số trang bài tập.|Write down the homework page number.|“Write down” là ghi lại; “page number” là số trang.
Bài tập ở trang mười sáu.|The homework is on page sixteen.|“On page sixteen” chỉ trang sách có bài tập.
Bạn đã làm xong bài chưa?|Have you finished your homework?|“Have you finished” hỏi việc đã hoàn thành hay chưa.
Tôi chưa làm xong bài Toán.|I haven't finished my math homework.|“Haven't finished” nghĩa là chưa hoàn thành đến lúc này.
Tôi sẽ làm bài sau bữa tối.|I'll do it after dinner.|“I'll” nói kế hoạch; “after dinner” chỉ thời gian.
Hạn nộp bài là khi nào?|When is it due?|“Due” hỏi thời hạn phải nộp; “it” thay cho bài tập.
Bài tập phải nộp vào thứ Tư.|The homework is due on Wednesday.|“On Wednesday” chỉ ngày; “is due” là đến hạn.
Tôi ghi hạn nộp vào vở.|I write the due date in my notebook.|“Due date” là ngày hạn nộp; “in” chỉ ghi vào vở.
Hãy xem lại thời khóa biểu ngày mai.|Check tomorrow's timetable again.|“Tomorrow's” là của ngày mai; “again” là lần nữa.
Ngày mai tôi có tiết Thể dục và Âm nhạc.|I have PE and music tomorrow.|“And” nối hai môn; “tomorrow” chỉ ngày mai.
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
