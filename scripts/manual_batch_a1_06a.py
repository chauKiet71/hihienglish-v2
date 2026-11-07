import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-05-15": '''
Tôi muốn giới thiệu bạn thân của mình.|I'd like to introduce my best friend.|“I'd like to” là cách nói lịch sự; “best friend” là bạn thân nhất.
Bạn ấy tên là Nhi.|Her name is Nhi.|“Her” chỉ bạn nữ; “her name” số ít đi với “is”.
Nhi học cùng lớp với tôi.|Nhi is in my class.|“In my class” diễn tả học cùng lớp; tên riêng số ít đi với “is”.
Bạn ấy sống gần nhà tôi.|She lives near my house.|“She” làm “live” thêm “s”; “near” nghĩa là gần.
Bạn ấy có tóc dài và đen.|She has long black hair.|Hai tính từ “long” và “black” đứng trước danh từ không đếm được “hair”.
Nhi rất tốt bụng.|Nhi is very kind.|“Very” tăng mức độ của tính từ “kind”.
Bạn ấy thích chơi cầu lông.|She likes playing badminton.|Chủ ngữ số ít làm “like” thêm “s”; “playing” chỉ sở thích.
Chúng tôi thường chơi cùng nhau.|We often play together.|“Often” chỉ tần suất và đứng trước động từ “play”.
Tôi muốn mời Nhi đi chơi.|I want to invite Nhi out.|“Want to + động từ nguyên mẫu” diễn tả mong muốn; “invite ... out” là rủ đi chơi.
Tôi sẽ viết lời nhắn cho bạn ấy.|I'll write her a message.|“I'll” là “I will”; “write her a message” là viết lời nhắn cho cô ấy.
Chào Nhi, bạn rảnh vào thứ Bảy không?|Hi Nhi, are you free on Saturday?|“Are you free” hỏi có rảnh không; “on” dùng với ngày trong tuần.
Chúng ta đi công viên nhé.|Let's go to the park.|“Let's + động từ nguyên mẫu” đưa ra lời đề nghị cùng đi.
Tôi có thể gặp bạn lúc ba giờ.|I can meet you at three o'clock.|Sau “can” dùng “meet” nguyên mẫu; “at” đứng trước giờ.
Hãy nhắn lại cho tôi nhé.|Please text me back.|“Text me back” nghĩa là nhắn trả lời; “please” làm lời nhờ lịch sự.
Nhi trả lời rằng bạn ấy rảnh.|Nhi says she is free.|“Says” đi với “Nhi” số ít; mệnh đề sau nêu lời đáp.
Bạn ấy muốn rủ thêm Mai.|She wants to invite Mai too.|“Wants to” đi với “she”; “too” nghĩa là cũng.
Tôi sẽ nhắn địa điểm cho Mai.|I'll text Mai the place.|“Text + người + thông tin” nghĩa là nhắn thông tin cho người đó.
Chúng tôi sẽ gặp nhau trước cổng công viên.|We will meet in front of the park gate.|“Will meet” nói kế hoạch tương lai; “in front of” là phía trước.
Tôi rất vui khi được đi cùng bạn bè.|I'm happy to go with my friends.|“Happy to + động từ nguyên mẫu” diễn tả niềm vui khi làm một việc.
Tôi sẽ mang theo một cây vợt cầu lông.|I'll bring a badminton racket.|“I'll” nói việc sẽ làm; “a badminton racket” là một cây vợt cầu lông.
''',
    "a1-06-01": '''
Đây là một cây bút mực.|This is a pen.|“A pen” là một cây bút mực; danh từ đếm được số ít cần “a”.
Đó là một cây bút chì.|That is a pencil.|“That is” dùng để chỉ đồ vật ở xa hơn; “a pencil” là bút chì.
Tôi có một quyển vở.|I have a notebook.|“A notebook” là danh từ đếm được số ít nên có “a”.
Bạn ấy có một quyển sách.|She has a book.|“She” đi với “has”; “a book” là một quyển sách.
Đây là cặp sách của tôi.|This is my school bag.|“My” chỉ sự sở hữu; “school bag” là cặp dùng đi học.
Thước kẻ ở trên bàn.|The ruler is on the desk.|“On” chỉ vị trí trên bề mặt; “the ruler” là thước đã biết.
Tôi cần một cục tẩy.|I need an eraser.|Dùng “an” trước âm nguyên âm đầu của “eraser”.
Bạn có đồ gọt bút chì không?|Do you have a pencil sharpener?|Câu hỏi hiện tại đơn với “you” dùng “do”; “a” đứng trước danh từ số ít.
Cái kéo ở trong hộp.|The scissors are in the box.|“Scissors” luôn ở dạng số nhiều khi chỉ cái kéo nên dùng “are”.
Tôi có một cây bút đánh dấu.|I have a highlighter.|“A highlighter” là bút đánh dấu; danh từ số ít dùng “a”.
Giấy ở bên cạnh máy tính.|The paper is next to the computer.|“Next to” nghĩa là bên cạnh; “paper” là giấy nói chung.
Đây là một tờ giấy.|This is a sheet of paper.|“A sheet of paper” là một tờ giấy; “paper” thường không đếm trực tiếp.
Giáo viên có một cái bảng.|The teacher has a board.|“The teacher” số ít nên dùng “has”; “a board” là một cái bảng.
Tôi viết bằng bút mực.|I write with a pen.|“With a pen” chỉ dụng cụ dùng để viết.
Bạn ấy vẽ bằng bút chì.|He draws with a pencil.|“He” làm “draw” thêm “s”; “with” chỉ dụng cụ.
Tôi có một hộp bút.|I have a pencil case.|“Pencil case” là hộp bút; danh từ số ít cần “a”.
Tập tài liệu ở trên ghế.|The folder is on the chair.|“Folder” là tập đựng tài liệu; “on” chỉ vị trí trên ghế.
Chúng tôi dùng máy tính trong lớp.|We use computers in class.|“Computers” số nhiều chỉ máy tính nói chung; “in class” là trong giờ học.
Tôi mở sách giáo khoa.|I open my textbook.|“Textbook” là sách giáo khoa; “my” chỉ cuốn của người nói.
Xin hãy cất đồ dùng học tập.|Please put away your school supplies.|“Put away” nghĩa là cất gọn; “please” làm lời yêu cầu lịch sự.
''',
    "a1-06-02": '''
Đây là cái gì?|What is this?|“What” hỏi tên đồ vật; “this” chỉ vật ở gần.
Đó là cái gì?|What is that?|“That” dùng khi chỉ đồ vật ở xa hơn người nói.
Đây có phải bút mực không?|Is this a pen?|Câu hỏi với “be” đảo “is” lên trước “this”; “a pen” là danh từ số ít.
Vâng, đây là bút mực.|Yes, it is a pen.|“It” thay cho đồ vật đã hỏi; “a” dùng trước “pen”.
Không, đây là bút chì.|No, it is a pencil.|“No” bác bỏ lựa chọn trước; “a pencil” nêu tên đúng.
Bạn gọi vật này là gì?|What do you call this?|“Do” tạo câu hỏi hiện tại đơn với “you”; “call” là gọi tên.
Nó là một cái thước.|It's a ruler.|“It's” là “it is”; “a ruler” là một cái thước.
Vật đó dùng để làm gì?|What is that for?|“What ... for?” hỏi công dụng của một vật.
Nó dùng để vẽ đường thẳng.|It's for drawing straight lines.|Sau giới từ “for”, động từ “draw” dùng dạng “-ing”.
Tên của vật này là gì?|What is this called?|“Is ... called” hỏi tên gọi theo dạng bị động.
Nó được gọi là cục tẩy.|It's called an eraser.|“It's called” nghĩa là nó được gọi là; “an” đứng trước “eraser”.
Bạn có biết từ này không?|Do you know this word?|Câu hỏi hiện tại đơn với “you” dùng “do”.
Tôi không biết tên tiếng Anh của nó.|I don't know its English name.|“Don't know” là phủ định hiện tại đơn với “I”; “its” chỉ của đồ vật.
Bạn có thể nói tên nó không?|Can you say its name?|Sau “can” dùng động từ nguyên mẫu “say”; “its” chỉ đồ vật.
Xin hãy nói lại từ đó.|Please say that word again.|“Again” yêu cầu lặp lại; “please” làm lời nhờ lịch sự.
Đây có phải hộp bút không?|Is this a pencil case?|Câu hỏi với “is” đặt trước “this”; “a pencil case” là hộp bút.
Đúng, đây là hộp bút của tôi.|Yes, it's my pencil case.|“It's” là “it is”; “my” chỉ sở hữu.
Cái kéo ở đâu?|Where are the scissors?|“Scissors” là danh từ số nhiều nên câu hỏi dùng “are”.
Chúng ở trong ngăn kéo.|They are in the drawer.|“They” thay cho “scissors” số nhiều; “in” chỉ vị trí bên trong.
Cảm ơn, bây giờ tôi biết tên vật đó.|Thanks, now I know its name.|“Now” chỉ kết quả hiện tại; “its name” là tên của đồ vật.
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
