import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-12-03": '''
Bạn đang học lớp mấy?|What grade are you in?|“What grade” hỏi khối lớp; “are you in” là đang học ở.
Tôi đang học lớp Năm.|I'm in fifth grade.|“In fifth grade” diễn tả đang học khối lớp Năm.
Bạn học lớp nào trong khối Năm?|Which fifth-grade class are you in?|“Which ... class” hỏi lớp cụ thể trong cùng một khối.
Tôi học lớp 5A.|I'm in class 5A.|“In class 5A” nêu tên lớp cụ thể.
Em gái tôi học lớp Ba.|My younger sister is in third grade.|“Third grade” là lớp Ba; chủ ngữ số ít đi với “is”.
Anh trai tôi học lớp Bảy.|My older brother is in seventh grade.|“Seventh grade” là lớp Bảy.
Chúng tôi học cùng lớp.|We're in the same class.|“The same class” nghĩa là cùng một lớp.
Bạn tôi học lớp 5B.|My friend is in class 5B.|“In class 5B” chỉ lớp của bạn tôi.
Lớp tôi có hai mươi học sinh.|My class has twenty students.|“Has” đi với “my class” số ít; “students” là số nhiều.
Lớp học của tôi ở tầng hai.|My classroom is on the second floor.|“On the second floor” chỉ tầng hai của tòa nhà.
Lớp học của chúng tôi khá rộng.|Our classroom is quite large.|“Our” chỉ sở hữu chung; “quite” là khá.
Thầy Minh dạy lớp tôi.|Mr. Minh teaches my class.|“Teaches” đi với chủ ngữ số ít; “my class” là lớp tôi.
Bạn có học cùng lớp với Lan không?|Are you in the same class as Lan?|“The same ... as” nghĩa là cùng lớp với Lan.
Có, Lan ngồi cạnh tôi.|Yes, Lan sits next to me.|“Sits” đi với Lan số ít; “next to” là bên cạnh.
Không, Lan học lớp khác.|No, Lan is in a different class.|“A different class” là một lớp khác.
Lớp 5A ở đâu?|Where is class 5A?|“Where” hỏi vị trí của lớp 5A.
Lớp 5A ở cuối hành lang.|Class 5A is at the end of the hallway.|“At the end of” nghĩa là ở cuối; “hallway” là hành lang.
Ngày mai lớp tôi có tiết Mĩ thuật.|My class has art tomorrow.|“Has art” nói lớp có môn Mĩ thuật; “tomorrow” là ngày mai.
Tôi thích học cùng các bạn trong lớp.|I like learning with my classmates.|“Classmates” là bạn cùng lớp; “like learning” nêu sở thích.
Năm tới tôi sẽ lên lớp Sáu.|Next year, I'll be in sixth grade.|“I'll be” nói tình trạng trong tương lai; “sixth grade” là lớp Sáu.
''',
    "a1-12-04": '''
Giờ học bắt đầu lúc mấy giờ?|What time do classes start?|“What time” hỏi giờ; “do” đi với “classes” số nhiều.
Giờ học bắt đầu lúc bảy rưỡi.|Classes start at seven thirty.|“At” đứng trước giờ cụ thể; “classes” số nhiều.
Trường bạn bắt đầu học lúc mấy giờ?|What time does your school start?|“Does” đi với “your school” số ít; động từ chính giữ dạng “start”.
Trường tôi bắt đầu học lúc tám giờ.|My school starts at eight.|“Starts” đi với “my school” số ít.
Hôm nay tiết đầu bắt đầu lúc tám giờ.|The first class starts at eight today.|“First class” là tiết đầu; “starts” đi với chủ ngữ số ít.
Tiết Toán bắt đầu lúc tám giờ mười lăm.|Math starts at eight fifteen.|“At eight fifteen” chỉ tám giờ mười lăm.
Bạn đến trường lúc mấy giờ?|What time do you get to school?|“Get to school” nghĩa là đến trường; “what time” hỏi giờ.
Tôi đến trường lúc bảy giờ.|I get to school at seven.|“At seven” nêu giờ đến trường.
Bạn có đến trước giờ học không?|Do you arrive before class starts?|“Before” chỉ đến sớm hơn thời điểm bắt đầu học.
Có, tôi đến sớm mười phút.|Yes, I arrive ten minutes early.|“Ten minutes early” nghĩa là sớm mười phút.
Chuông reo lúc bảy giờ hai mươi lăm.|The bell rings at seven twenty-five.|“Rings” đi với “the bell” số ít.
Chúng tôi vào lớp sau tiếng chuông.|We go into class after the bell.|“After the bell” chỉ sau khi chuông reo.
Giờ học tiếng Anh bắt đầu lúc mấy giờ?|What time does English class start?|“Does” đi với “English class” số ít.
Tiết tiếng Anh bắt đầu lúc chín giờ.|English class starts at nine.|“At nine” là lúc chín giờ.
Thứ Hai chúng ta bắt đầu sớm hơn.|We start earlier on Mondays.|“Earlier” là sớm hơn; “on Mondays” chỉ các ngày thứ Hai.
Thứ Sáu chúng ta bắt đầu muộn hơn.|We start later on Fridays.|“Later” là muộn hơn; “on Fridays” chỉ các ngày thứ Sáu.
Đừng đến muộn giờ học.|Don't be late for class.|“Don't” tạo lời nhắc không làm; “late for class” là muộn học.
Tôi xem đồng hồ trước khi đi học.|I check the clock before I leave for school.|“Before” nối hai hành động theo thứ tự thời gian.
Bây giờ là bảy giờ mười phút.|It's seven ten now.|“It's” được dùng để nói giờ; “now” là bây giờ.
Chúng ta còn hai mươi phút trước giờ học.|We have twenty minutes before class starts.|“Have twenty minutes” chỉ thời gian còn lại.
''',
    "a1-12-05": '''
Môn học yêu thích của bạn là gì?|What's your favorite subject?|“Favorite subject” là môn học thích nhất.
Môn học yêu thích của tôi là tiếng Anh.|My favorite subject is English.|“English” viết hoa; “is” nối chủ ngữ với tên môn.
Tôi thích học từ mới.|I like learning new words.|“Like learning” nêu sở thích; “new words” là từ mới.
Em gái tôi thích môn Toán nhất.|My younger sister likes math best.|“Likes” đi với chủ ngữ số ít; “best” nhấn mạnh thích nhất.
Em ấy thích giải bài toán.|She likes solving math problems.|“Likes solving” nói hoạt động yêu thích; “math problems” là bài toán.
Bạn có thích môn Khoa học không?|Do you like science?|“Do you like” hỏi sở thích; “science” là môn Khoa học.
Có, tôi thích làm thí nghiệm.|Yes, I like doing experiments.|“Like doing” diễn tả sở thích làm một việc.
Tôi thích môn Mĩ thuật hơn môn Lịch sử.|I prefer art to history.|“Prefer A to B” nghĩa là thích A hơn B.
Tôi thích vẽ tranh trong giờ Mĩ thuật.|I enjoy drawing in art class.|“Enjoy drawing” là thích vẽ; “in art class” chỉ giờ học.
Bố tôi từng thích môn Địa lý.|My father used to like geography.|“Used to” nói sở thích trong quá khứ.
Bạn tôi thích môn Thể dục.|My friend likes PE.|“Likes” thêm “s” với chủ ngữ số ít; “PE” là Thể dục.
Bạn ấy thích chạy và chơi bóng.|My friend likes running and playing ball games.|“And” nối hai hoạt động yêu thích.
Môn Âm nhạc cũng rất vui.|Music is fun too.|“Too” nghĩa là cũng; “fun” là vui.
Tôi thích hát cùng bạn bè.|I like singing with my friends.|“Like singing” diễn tả sở thích; “with” chỉ cùng ai.
Tôi không thích bài kiểm tra khó.|I don't like difficult tests.|“Don't like” là không thích; “difficult” tả bài kiểm tra.
Nhưng tôi thích học điều mới.|But I like learning new things.|“But” chuyển sang ý đối lập; “new things” là điều mới.
Thầy giáo hỏi cả lớp về môn học yêu thích.|The teacher asks the class about their favorite subjects.|“Asks ... about” nghĩa là hỏi về một chủ đề.
Ba học sinh chọn môn Tin học.|Three students choose computer science.|“Three students” số nhiều nên động từ “choose” không thêm “s”.
Tôi thích môn học này vì giáo viên rất tốt.|I like this subject because the teacher is kind.|“Because” nêu lý do; “kind” là tốt bụng.
Ngày mai tôi có tiết học yêu thích.|I have my favorite class tomorrow.|“Favorite class” là tiết học yêu thích; “tomorrow” là ngày mai.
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
