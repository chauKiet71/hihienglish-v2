import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-12-09": '''
Tôi ngồi vào chỗ của mình.|I sit down at my desk.|“Sit down” là ngồi xuống; “at my desk” chỉ chỗ học.
Tôi mở sách giáo khoa.|I open my textbook.|“Open” là mở; “my textbook” là sách giáo khoa của tôi.
Cả lớp nghe giáo viên nói.|The class listens to the teacher.|“Listen to” là lắng nghe; “the class” số ít đi với “listens”.
Giáo viên viết một câu lên bảng.|The teacher writes a sentence on the board.|“Writes” đi với chủ ngữ số ít; “on the board” chỉ nơi viết.
Tôi chép câu đó vào vở.|I copy the sentence into my notebook.|“Into my notebook” chỉ nơi chép câu vào.
Chúng tôi đọc to từ mới.|We read the new words aloud.|“Aloud” nghĩa là thành tiếng; “new words” là từ mới.
Tôi giơ tay khi muốn hỏi.|I raise my hand when I want to ask a question.|“When” chỉ lúc muốn hỏi; “raise my hand” là giơ tay.
Giáo viên gọi tên tôi.|The teacher calls my name.|“Calls” đi với chủ ngữ số ít; “my name” là tên tôi.
Tôi đứng lên để trả lời.|I stand up to answer.|“To answer” nêu mục đích đứng lên.
Bạn bên cạnh giúp tôi đọc từ khó.|The student next to me helps me read a difficult word.|“Next to me” chỉ người ngồi cạnh; “helps me read” là giúp tôi đọc.
Chúng tôi làm bài tập theo cặp.|We do the exercise in pairs.|“In pairs” nghĩa là theo từng cặp.
Tôi nói tiếng Anh với bạn cùng cặp.|I speak English with my partner.|“With my partner” chỉ người cùng thực hành.
Trong giờ Toán, tôi giải các bài toán.|In math class, I solve problems.|“In math class” chỉ môn học; “solve problems” là giải bài.
Tôi dùng bút chì để vẽ hình.|I use a pencil to draw shapes.|“To draw” nêu mục đích dùng bút chì.
Chúng tôi xem bản đồ trong giờ Địa lý.|We look at a map in geography class.|“Look at” là xem; “in ... class” chỉ giờ học.
Tôi đặt câu hỏi khi chưa hiểu.|I ask a question when I don't understand.|“When” chỉ tình huống; “don't understand” là chưa hiểu.
Giáo viên giải thích lại cho tôi.|The teacher explains it to me again.|“Explains ... to me” là giải thích cho tôi; “again” là lần nữa.
Tôi sửa câu trả lời của mình.|I correct my answer.|“Correct” là sửa cho đúng; “my answer” là câu trả lời của tôi.
Cuối giờ, tôi cất sách vào cặp.|At the end of class, I put my book in my bag.|“At the end of class” chỉ cuối giờ; “put ... in” là cất vào.
Tôi chào giáo viên trước khi ra về.|I say goodbye to the teacher before I leave.|“Before” chỉ hành động chào diễn ra trước lúc đi.
''',
    "a1-12-10": '''
Tôi thức dậy lúc sáu giờ.|I wake up at six.|“Wake up” là thức dậy; “at six” chỉ giờ.
Tôi ăn sáng trước khi đến trường.|I have breakfast before I go to school.|“Before” nối hai việc theo thứ tự thời gian.
Tôi đến trường lúc bảy giờ.|I get to school at seven.|“Get to school” nghĩa là đến trường.
Tôi gặp bạn ở cổng trường.|I meet my friends at the school gate.|“At the school gate” chỉ vị trí ở cổng trường.
Chúng tôi đi vào lớp cùng nhau.|We go into the classroom together.|“Into” chỉ chuyển động vào trong; “together” là cùng nhau.
Tiết đầu tiên bắt đầu lúc bảy rưỡi.|The first class starts at seven thirty.|“Starts” đi với chủ ngữ số ít; “at” chỉ giờ.
Chúng tôi học tiếng Anh vào buổi sáng.|We study English in the morning.|“In the morning” chỉ thời gian buổi sáng.
Tôi đọc một đoạn văn ngắn.|I read a short passage.|“Short” đứng trước “passage” để tả độ dài.
Sau đó, tôi có tiết Toán.|Then I have math.|“Then” nối sự việc tiếp theo trong ngày.
Tôi giải ba bài toán.|I solve three math problems.|“Three” đi với danh từ số nhiều “problems”.
Đến giờ nghỉ, tôi ra sân trường.|At break time, I go to the schoolyard.|“At break time” là giờ ra chơi; “schoolyard” là sân trường.
Tôi chơi với bạn bè.|I play with my friends.|“With” chỉ người cùng tham gia.
Tôi ăn trưa ở căng tin.|I have lunch in the cafeteria.|“Have lunch” là ăn trưa; “in the cafeteria” chỉ địa điểm.
Buổi chiều, chúng tôi học Mĩ thuật.|In the afternoon, we have art.|“In the afternoon” chỉ buổi chiều; “have art” là có tiết Mĩ thuật.
Tôi vẽ một bức tranh về ngôi nhà.|I draw a picture of a house.|“A picture of” chỉ bức tranh có hình gì.
Giờ học kết thúc lúc ba giờ.|Classes end at three.|“Classes” số nhiều đi với “end”; “at three” chỉ giờ.
Tôi lấy cặp và ra cổng.|I take my bag and go to the gate.|“And” nối hai hành động liên tiếp.
Mẹ đón tôi ở cổng trường.|My mother picks me up at the school gate.|“Picks me up” nghĩa là đón tôi.
Về nhà, tôi làm bài tập.|At home, I do my homework.|“Do my homework” là làm bài tập về nhà.
Tôi kể cho gia đình nghe về ngày học của mình.|I tell my family about my day at school.|“Tell ... about” là kể cho ai nghe về việc gì.
''',
    "a1-12-11": '''
Tôi nghe thấy từ “math”.|I hear the word “math”.|“The word” giới thiệu từ được nghe; “math” là môn Toán.
Người nói có tiết Toán hôm nay.|The speaker has math today.|“Has math” nghĩa là có tiết Toán; “has” đi với chủ ngữ số ít.
Tôi nghe thấy từ “English”.|I hear the word “English”.|“English” là tiếng Anh và luôn viết hoa.
Người nói thích môn tiếng Anh.|The speaker likes English.|“Likes” đi với “the speaker” số ít.
Tôi nghe thấy từ “science”.|I hear the word “science”.|“Science” là môn Khoa học.
Lớp học Khoa học bắt đầu lúc chín giờ.|Science class starts at nine.|“Starts” đi với “science class” số ít; “at nine” chỉ giờ.
Tôi nghe thấy từ “history”.|I hear the word “history”.|“History” là môn Lịch sử.
Người nói học Lịch sử vào thứ Ba.|The speaker studies history on Tuesday.|“Studies” đi với chủ ngữ số ít; “on” đứng trước thứ.
Tôi nghe thấy từ “geography”.|I hear the word “geography”.|“Geography” là môn Địa lý.
Người nói dùng bản đồ trong giờ Địa lý.|The speaker uses a map in geography class.|“Uses” đi với chủ ngữ số ít; “in ... class” chỉ giờ học.
Tôi nghe thấy cụm từ “Hoa Sen School”.|I hear the phrase “Hoa Sen School”.|“Phrase” là cụm từ; tên trường được giữ nguyên phần tên riêng.
Trường của người nói tên là Hoa Sen.|The speaker's school is called Hoa Sen.|“Speaker's” chỉ sở hữu; “is called” giới thiệu tên.
Tôi nghe thấy tên “Binh Minh School”.|I hear the name “Binh Minh School”.|“The name” chỉ tên riêng được nghe.
Bạn ấy học ở Trường Bình Minh.|The student goes to Binh Minh School.|“Goes to” có thể nói đang theo học tại trường.
Người nói nhắc đến môn Âm nhạc.|The speaker mentions music.|“Mentions” là nhắc đến; “music” là môn Âm nhạc.
Môn Âm nhạc là môn yêu thích của bạn ấy.|Music is the student's favorite subject.|“Favorite subject” là môn học yêu thích nhất.
Tôi nghe thấy tên “Trường Hòa Bình”.|I hear the name “Hoa Binh School”.|“The name” giới thiệu tên trường được nghe.
Trường Hòa Bình ở gần nhà.|Hoa Binh School is near the house.|“Near” nghĩa là gần; tên trường làm chủ ngữ.
Hãy chọn môn học bạn nghe thấy.|Choose the subject you hear.|“You hear” bổ nghĩa cho “the subject”; “choose” là chọn.
Hãy viết tên trường của người nói.|Write the name of the speaker's school.|“The name of” chỉ tên của trường; “speaker's” chỉ sở hữu.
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
