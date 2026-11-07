import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-04-15": '''
Đây là sơ đồ gia đình bạn à?|Is this your family tree?|Câu hỏi với “be” đảo “is” lên trước “this”; “family tree” là sơ đồ gia đình.
Đúng, đây là gia đình tôi.|Yes, this is my family.|“This is” dùng để giới thiệu; “my” chỉ gia đình của người nói.
Người ở giữa sơ đồ là ai?|Who is in the middle of the tree?|“Who” hỏi người; “in the middle of” chỉ vị trí ở giữa.
Đó là tôi.|That's me.|“That's” là “that is”; “me” dùng khi xác định người trong ảnh hoặc sơ đồ.
Người ở phía trên bạn là ai?|Who is above you?|“Above” chỉ vị trí cao hơn trên sơ đồ.
Đó là bố mẹ tôi.|They are my parents.|“They” chỉ hai người nên dùng “are”; “parents” là bố mẹ.
Mẹ bạn tên là gì?|What is your mother's name?|Dấu sở hữu “'s” chỉ tên của mẹ; “name” số ít dùng “is”.
Mẹ tôi tên là Lan.|My mother's name is Lan.|“Mother's name” là cụm sở hữu; tên riêng “Lan” viết hoa.
Bố bạn làm nghề gì?|What does your father do?|Câu hỏi hiện tại đơn với “your father” số ít dùng “does”.
Bố tôi là bác sĩ.|My father is a doctor.|Danh từ nghề nghiệp số ít “doctor” cần mạo từ “a”.
Người bên trái bạn là ai?|Who is to your left?|“To your left” chỉ vị trí bên trái của người được hỏi.
Đó là anh trai tôi.|That's my older brother.|“Older brother” là anh trai; “that” chỉ người trong sơ đồ.
Bạn có em gái không?|Do you have a younger sister?|Câu hỏi hiện tại đơn với “you” dùng “do”.
Có, em ấy ở bên phải tôi.|Yes, she is to my right.|“To my right” chỉ vị trí bên phải; “she” thay cho em gái.
Ông bà bạn ở đâu trên sơ đồ?|Where are your grandparents on the tree?|“Grandparents” số nhiều nên câu hỏi với “be” dùng “are”.
Họ ở hàng trên cùng.|They are in the top row.|“They” số nhiều đi với “are”; “top row” là hàng trên cùng.
Gia đình bạn có bao nhiêu người?|How many people are in your family?|“How many” hỏi số lượng; “people” đi với “are”.
Gia đình tôi có năm người.|There are five people in my family.|“There are” giới thiệu số lượng năm người.
Gia đình bạn thật thân thiết.|Your family is very close.|“Close” là tính từ chỉ quan hệ thân thiết; “your family” đi với “is”.
Cảm ơn, chúng tôi thường ở bên nhau.|Thanks, we often spend time together.|“Often” đứng trước động từ thường; “spend time together” là dành thời gian bên nhau.
''',
    "a1-05-01": '''
Đây là bạn thân của tôi.|This is my best friend.|“Best friend” nghĩa là bạn thân nhất; “my” chỉ quan hệ với người nói.
Bạn ấy tên là Linh.|Her name is Linh.|“Her” chỉ bạn nữ; “her name” số ít đi với “is”.
Chúng tôi học cùng lớp.|We are in the same class.|“The same class” nghĩa là cùng một lớp; “we” đi với “are”.
Chúng tôi gặp nhau ở trường.|We met at school.|“Met” là quá khứ của “meet”, nói lần đầu hai người gặp nhau.
Linh sống gần nhà tôi.|Linh lives near my house.|Tên riêng số ít làm “live” thêm “s”; “near” là gần.
Bạn ấy mười ba tuổi.|She is thirteen years old.|Tuổi dùng “be + số tuổi + years old”; “she” đi với “is”.
Bạn ấy rất thân thiện.|She is very friendly.|“Very” đứng trước tính từ “friendly” để tăng mức độ.
Bạn ấy thường giúp tôi.|She often helps me.|“Often” chỉ tần suất; “she” làm “help” thêm “s”.
Linh thích đọc sách.|Linh likes reading books.|Sau “likes” có thể dùng động từ dạng “-ing” để nói sở thích.
Tôi cũng thích đọc sách.|I like reading books too.|“Too” đặt cuối câu để diễn đạt ý “cũng”.
Chúng tôi cùng chơi cầu lông.|We play badminton together.|“Together” nghĩa là cùng nhau; “we” dùng động từ “play” không thêm “s”.
Chúng tôi nói chuyện sau giờ học.|We talk after school.|“After school” là sau giờ học; hiện tại đơn nói thói quen.
Bạn ấy biết lắng nghe.|She is a good listener.|“A good listener” là người biết lắng nghe; danh từ số ít cần “a”.
Tôi tin tưởng Linh.|I trust Linh.|“Trust” là động từ nghĩa là tin tưởng; tên riêng làm tân ngữ.
Chúng tôi giúp nhau làm bài tập.|We help each other with homework.|“Each other” diễn tả hành động qua lại; “with homework” nêu việc giúp.
Linh luôn nhớ sinh nhật tôi.|Linh always remembers my birthday.|“Always” đứng trước động từ thường; “Linh” làm “remember” thêm “s”.
Tôi thích ở bên bạn ấy.|I like spending time with her.|Sau “like” có thể dùng “spending”; “with her” nghĩa là cùng bạn ấy.
Chúng tôi đôi khi đi công viên.|We sometimes go to the park.|“Sometimes” chỉ tần suất và đứng trước động từ “go”.
Linh là một người bạn tốt.|Linh is a good friend.|“A good friend” là cụm danh từ số ít; tính từ “good” đứng trước “friend”.
Tôi rất vui vì có bạn ấy.|I'm glad to have her as a friend.|“Glad to + động từ nguyên mẫu” diễn tả niềm vui; “as a friend” nêu vai trò.
''',
    "a1-05-02": '''
Chào bạn, bạn tên là gì?|Hi, what's your name?|“What's” rút gọn từ “what is”; “hi” là lời chào thân mật.
Tôi tên là An.|My name is An.|“My name” là chủ ngữ số ít nên đi với “is”.
Tôi có thể biết tên bạn không?|May I have your name?|“May I” là cách hỏi lịch sự; “have your name” là xin biết tên.
Bạn muốn tôi gọi bạn là gì?|What would you like me to call you?|“Would you like” hỏi mong muốn một cách lịch sự; “call you” là gọi bạn.
Bạn có biệt danh không?|Do you have a nickname?|Câu hỏi hiện tại đơn với “you” dùng trợ động từ “do”.
Biệt danh của tôi là Bin.|My nickname is Bin.|“My nickname” là chủ ngữ số ít nên dùng “is”.
Tôi có thể gọi bạn là Bin không?|Can I call you Bin?|“Can I” dùng để xin phép; sau “can” dùng “call”.
Được, mọi người đều gọi tôi như vậy.|Yes, everyone calls me that.|“Everyone” là chủ ngữ số ít nên “call” thêm “s”.
Tên của bạn được viết thế nào?|How do you spell your name?|“How” hỏi cách làm; câu hỏi hiện tại đơn với “you” dùng “do”.
Tên tôi được viết là B-I-N.|My name is spelled B-I-N.|“Is spelled” nêu thứ tự các chữ cái trong tên.
Tôi phát âm tên bạn đúng chứ?|Am I saying your name correctly?|Hiện tại tiếp diễn đảo “am” trước “I” trong câu hỏi.
Vâng, bạn phát âm đúng.|Yes, you're saying it correctly.|“You're” là “you are”; “correctly” bổ nghĩa cho “saying”.
Xin lỗi, tôi quên tên bạn rồi.|Sorry, I forgot your name.|“Forgot” là quá khứ của “forget”; “sorry” mở đầu lời xin lỗi.
Bạn có thể nhắc lại tên mình không?|Could you tell me your name again?|“Could you” là lời nhờ lịch sự; “again” nghĩa là một lần nữa.
Tên tôi là Mai.|My name is Mai.|“My name” số ít đi với “is”; tên riêng “Mai” viết hoa.
Mai là một cái tên đẹp.|Mai is a beautiful name.|“A beautiful name” là cụm danh từ số ít; “beautiful” đứng trước “name”.
Bạn mới vào lớp này à?|Are you new to this class?|Câu hỏi với “be” đảo “are” lên trước “you”; “new to” là mới tham gia.
Vâng, hôm nay là ngày đầu tiên của tôi.|Yes, today is my first day.|“First” là số thứ tự; “today” nói thời điểm hiện tại.
Rất vui được gặp bạn, Mai.|Nice to meet you, Mai.|“Nice to meet you” dùng khi gặp lần đầu; tên người nghe tách bằng dấu phẩy.
Tôi cũng rất vui được gặp bạn.|Nice to meet you too.|“Too” ở cuối câu để đáp lại ý “tôi cũng vậy”.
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
