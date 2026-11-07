import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-03-15": '''
Sinh nhật bạn là ngày nào?|When is your birthday?|“When” hỏi thời gian; “your birthday” là chủ ngữ số ít nên dùng “is”.
Sinh nhật tôi là ngày 18 tháng 6.|My birthday is on 18 June.|“On” dùng trước ngày cụ thể; tên tháng “June” viết hoa.
Ngày đó là thứ mấy?|What day is that?|“What day” hỏi thứ trong tuần; “that” chỉ ngày vừa được nhắc.
Đó là thứ Bảy.|It's Saturday.|“It's” là “it is”; tên ngày trong tuần viết hoa.
Bạn muốn gặp nhau hôm đó không?|Do you want to meet that day?|Câu hỏi hiện tại đơn với “you” dùng “do”; “that day” chỉ ngày sinh nhật.
Có, chúng ta gặp nhau nhé.|Yes, let's meet.|“Let's + động từ nguyên mẫu” đưa ra lời đề nghị cùng gặp nhau.
Bạn rảnh lúc mấy giờ?|What time are you free?|“What time” hỏi giờ; “are” đứng trước “you” trong câu hỏi với “be”.
Tôi rảnh sau hai giờ chiều.|I'm free after two p.m.|“After” chỉ thời gian muộn hơn mốc hai giờ; “p.m.” là buổi chiều.
Ba giờ chiều có được không?|Is three p.m. okay?|Câu hỏi với “be” đặt “is” trước thời điểm được đề xuất.
Ba giờ chiều phù hợp với tôi.|Three p.m. works for me.|“Works for me” nghĩa là phù hợp với tôi; thời điểm là chủ ngữ số ít.
Chúng ta gặp nhau ở đâu?|Where shall we meet?|“Where” hỏi địa điểm; “shall we” dùng khi cùng sắp xếp cuộc gặp.
Chúng ta gặp ở quán cà phê nhé.|Let's meet at the café.|“At” nêu địa điểm gặp; “let's” là lời đề nghị.
Quán cà phê mở lúc mấy giờ?|What time does the café open?|“The café” số ít nên câu hỏi hiện tại đơn dùng “does”.
Quán mở lúc tám giờ sáng.|It opens at eight a.m.|“It” thay cho quán; động từ “open” thêm “s”.
Tôi sẽ mang một chiếc bánh.|I'll bring a cake.|“I'll” là “I will”; “a cake” là danh từ đếm được số ít.
Tôi sẽ đến sớm mười phút.|I'll arrive ten minutes early.|“Ten minutes early” diễn tả đến trước giờ hẹn mười phút.
Tôi có thể mời Mai đến không?|Can I invite Mai?|“Can I” xin phép; sau “can” dùng động từ nguyên mẫu “invite”.
Được chứ, hãy mời Mai.|Of course, invite Mai.|“Of course” thể hiện đồng ý; “invite” ở dạng mệnh lệnh.
Tôi sẽ nhắn cho Mai ngày và giờ.|I'll text Mai the date and time.|“Text + người + thông tin” nghĩa là nhắn thông tin cho người đó.
Hẹn gặp bạn vào thứ Bảy lúc ba giờ.|See you on Saturday at three o'clock.|“On” dùng với ngày và “at” dùng với giờ trong cùng một câu.
''',
    "a1-04-01": '''
Đây là gia đình tôi.|This is my family.|“This is” dùng để giới thiệu; “my” chỉ gia đình của người nói.
Đây là mẹ tôi.|This is my mother.|“Mother” nghĩa là mẹ; “my” đứng trước danh từ để chỉ quan hệ.
Đây là bố tôi.|This is my father.|“Father” nghĩa là bố; “this is” dùng khi chỉ người ở gần.
Tôi có một anh trai.|I have an older brother.|“Older brother” là anh trai; “an” đứng trước âm nguyên âm đầu của “older”.
Tôi có một em trai.|I have a younger brother.|“Younger brother” là em trai; “a” đứng trước danh từ số ít.
Tôi có một chị gái.|I have an older sister.|“Older sister” là chị gái; “an” đứng trước “older”.
Tôi có một em gái.|I have a younger sister.|“Younger sister” là em gái; “a” dùng với danh từ số ít.
Đây là ông nội tôi.|This is my grandfather.|“Grandfather” nghĩa là ông; tiếng Anh không phân biệt ông nội và ông ngoại bằng từ này.
Đây là bà ngoại tôi.|This is my grandmother.|“Grandmother” nghĩa là bà; tiếng Anh không phân biệt bên nội và bên ngoại bằng từ này.
Đây là con trai tôi.|This is my son.|“Son” là con trai; “my” chỉ quan hệ với người nói.
Đây là con gái tôi.|This is my daughter.|“Daughter” là con gái; “this is” dùng để giới thiệu.
Đây là chồng tôi.|This is my husband.|“Husband” nghĩa là chồng; “my” đứng trước danh từ quan hệ.
Đây là vợ tôi.|This is my wife.|“Wife” nghĩa là vợ; “this is” giới thiệu người đang có mặt.
Tôi có một cô ruột.|I have an aunt.|“Aunt” là cô hoặc dì; “an” dùng vì “aunt” bắt đầu bằng âm nguyên âm.
Tôi có một chú ruột.|I have an uncle.|“Uncle” là chú hoặc bác trai; “an” đứng trước âm nguyên âm.
Đây là anh họ tôi.|This is my cousin.|“Cousin” là anh chị em họ; tiếng Anh không chỉ rõ tuổi hoặc giới trong từ này.
Đây là cháu gái của tôi.|This is my granddaughter.|“Granddaughter” chỉ cháu gái của ông hoặc bà; “this is” dùng để giới thiệu.
Mẹ và bố tôi đang ở đây.|My mother and father are here.|Hai người nối bằng “and” tạo chủ ngữ số nhiều nên dùng “are”.
Em trai và em gái tôi đang chơi.|My younger brother and sister are playing.|Hai người là chủ ngữ số nhiều nên dùng “are playing”.
Tôi yêu gia đình mình.|I love my family.|“Love” là động từ chỉ tình cảm; “my family” là tân ngữ.
''',
    "a1-04-02": '''
Đây là mẹ tôi, Hoa.|This is my mother, Hoa.|“This is” dùng để giới thiệu; dấu phẩy tách tên khỏi từ chỉ quan hệ.
Tên mẹ tôi là Hoa.|My mother's name is Hoa.|Dấu sở hữu “'s” sau “mother” diễn tả tên của mẹ.
Mẹ tôi là giáo viên.|My mother is a teacher.|“My mother” số ít dùng “is”; nghề số ít “teacher” cần “a”.
Mẹ tôi làm việc ở trường.|My mother works at a school.|Chủ ngữ số ít “my mother” làm “work” thêm “s”.
Mẹ tôi thích đọc sách.|My mother likes reading books.|“Likes” đi với chủ ngữ số ít; sau “likes” có thể dùng “reading”.
Mẹ tôi rất tốt bụng.|My mother is very kind.|“Very” đứng trước tính từ “kind” để tăng mức độ.
Đây là bố tôi, Minh.|This is my father, Minh.|“My father” giới thiệu bố; tên riêng “Minh” viết hoa.
Tên bố tôi là Minh.|My father's name is Minh.|“Father's” là sở hữu cách; “name” số ít đi với “is”.
Bố tôi là bác sĩ.|My father is a doctor.|“A” đứng trước danh từ nghề nghiệp số ít “doctor”.
Bố tôi làm việc ở bệnh viện.|My father works at a hospital.|“Works” là hiện tại đơn với chủ ngữ số ít “my father”.
Bố tôi thích nấu ăn.|My father likes cooking.|Sau “likes” có thể dùng động từ dạng “-ing” để nói sở thích.
Bố tôi rất vui tính.|My father is very funny.|“Funny” là tính từ nói người hài hước; “very” tăng mức độ.
Đây là bố mẹ tôi.|These are my parents.|“Parents” số nhiều nên dùng “these are” khi giới thiệu hai người ở gần.
Bố mẹ tôi sống cùng tôi.|My parents live with me.|“Parents” là chủ ngữ số nhiều nên dùng “live”, không thêm “s”.
Bố mẹ tôi đến từ Đà Nẵng.|My parents are from Da Nang.|“Parents” số nhiều đi với “are”; “from” chỉ xuất xứ.
Mẹ tôi bốn mươi tuổi.|My mother is forty years old.|Tuổi dùng động từ “be”; “my mother” đi với “is”.
Bố tôi bốn mươi hai tuổi.|My father is forty-two years old.|Số ghép “forty-two” dùng dấu gạch nối; “years” số nhiều.
Bố mẹ tôi đều thích âm nhạc.|Both of my parents like music.|“Both of” chỉ cả hai; chủ ngữ số nhiều dùng “like”.
Tôi muốn giới thiệu bố mẹ với bạn.|I'd like you to meet my parents.|“I'd like you to meet” là cách lịch sự để giới thiệu người khác.
Rất vui được gặp bố mẹ bạn.|It's nice to meet your parents.|“It's nice to meet” dùng khi gặp lần đầu; “your parents” là bố mẹ của người nghe.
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
