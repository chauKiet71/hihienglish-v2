import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-06-03": '''
Cây bút này màu xanh dương.|This pen is blue.|“Blue” là tính từ màu sắc đứng sau “is” khi mô tả đồ vật.
Quyển vở đó màu đỏ.|That notebook is red.|“That” chỉ vật ở xa hơn; “red” là tính từ sau “is”.
Cái thước của tôi màu vàng.|My ruler is yellow.|“My” chỉ sở hữu; “yellow” nêu màu của thước.
Cặp sách của bạn màu gì?|What color is your school bag?|“What color” hỏi màu; “your school bag” số ít dùng “is”.
Cặp sách của tôi màu đen.|My school bag is black.|“My school bag” là chủ ngữ số ít nên đi với “is”.
Cái bảng màu trắng.|The board is white.|“The board” chỉ cái bảng đã biết; “white” là màu trắng.
Đây là một cây bút chì màu xanh lá.|This is a green pencil.|Tính từ màu “green” đứng trước danh từ “pencil”.
Tôi có một cục tẩy màu hồng.|I have a pink eraser.|“Pink” đứng trước “eraser”; mạo từ “a” đứng trước âm /p/ của “pink”.
Hộp bút màu tím ở trên bàn.|The purple pencil case is on the desk.|“Purple” đứng trước danh từ “pencil case”; “on” chỉ vị trí trên bàn.
Cái kéo màu xám ở trong ngăn kéo.|The grey scissors are in the drawer.|“Scissors” là danh từ số nhiều nên dùng “are”; “grey” đứng trước nó.
Quyển sách này có bìa màu cam.|This book has an orange cover.|“Has” đi với chủ ngữ số ít; “an” đứng trước âm nguyên âm đầu của “orange”.
Bút đánh dấu của tôi màu vàng.|My highlighter is yellow.|“My highlighter” số ít đi với “is”; “yellow” là tính từ chỉ màu.
Hai cây bút này màu xanh dương.|These two pens are blue.|“These two pens” số nhiều nên dùng “are”.
Ba quyển vở đó màu nâu.|Those three notebooks are brown.|“Those” chỉ nhiều vật ở xa; “notebooks” số nhiều dùng “are”.
Tôi thích cây bút màu đỏ.|I like the red pen.|“Red” đứng trước danh từ “pen”; “the” chỉ cây bút cụ thể.
Bạn muốn quyển vở màu xanh lá không?|Do you want the green notebook?|“Do” tạo câu hỏi hiện tại đơn với “you”; “green” đứng trước “notebook”.
Không, tôi muốn quyển màu trắng.|No, I want the white one.|“One” thay cho “notebook” để tránh lặp; “white” đứng trước “one”.
Cây bút nào là của bạn?|Which pen is yours?|“Which” hỏi chọn cây bút; “yours” là đại từ sở hữu.
Cây bút màu đen là của tôi.|The black pen is mine.|“Mine” là đại từ sở hữu, không cần danh từ theo sau.
Màu của cặp sách và hộp bút giống nhau.|The school bag and pencil case are the same color.|Hai đồ vật nối bằng “and” là chủ ngữ số nhiều nên dùng “are”.
''',
    "a1-06-04": '''
Tôi có một cây bút.|I have one pen.|Sau số “one”, danh từ “pen” dùng số ít.
Bạn có hai cây bút chì.|You have two pencils.|Sau “two”, danh từ “pencil” thêm “s”.
Trên bàn có ba quyển vở.|There are three notebooks on the desk.|“There are” dùng với số nhiều; “on” chỉ vị trí trên bàn.
Trong cặp có bốn quyển sách.|There are four books in the bag.|“In the bag” chỉ vị trí bên trong; “books” số nhiều.
Tôi cần năm tờ giấy.|I need five sheets of paper.|“Paper” thường không đếm trực tiếp; dùng “sheets of paper” để đếm tờ.
Hộp này có sáu cây bút màu.|This box has six colored pencils.|“This box” số ít dùng “has”; “pencils” số nhiều sau “six”.
Lớp chúng tôi có bảy cái bàn.|Our classroom has seven desks.|“Our classroom” số ít đi với “has”; “desks” số nhiều.
Có tám cái ghế trong phòng.|There are eight chairs in the room.|“There are” giới thiệu tám chiếc ghế; “chairs” số nhiều.
Tôi thấy chín cây bút trên bàn.|I see nine pens on the desk.|“Pens” số nhiều sau “nine”; “on” là ở trên.
Giáo viên có mười quyển sách.|The teacher has ten books.|“The teacher” số ít dùng “has”; “books” số nhiều.
Bạn có bao nhiêu cây bút?|How many pens do you have?|“How many” hỏi số lượng danh từ đếm được số nhiều; “do” đi với “you”.
Tôi có ba cây bút.|I have three pens.|“Three” đi với danh từ số nhiều “pens”.
Có bao nhiêu quyển vở trên bàn?|How many notebooks are on the desk?|“Notebooks” là số nhiều nên câu hỏi với “be” dùng “are”.
Có hai quyển vở trên bàn.|There are two notebooks on the desk.|“There are” dùng với “two notebooks”.
Trong hộp không có cục tẩy nào.|There are no erasers in the box.|“No” đứng trước danh từ số nhiều “erasers” để nói không có.
Tôi chỉ có một cục tẩy.|I have only one eraser.|“Only one” nhấn mạnh số lượng một; “eraser” dùng số ít.
Chúng tôi có thêm hai cái thước.|We have two more rulers.|“Two more” nghĩa là thêm hai; “rulers” số nhiều.
Hãy đếm những chiếc ghế.|Count the chairs.|Câu mệnh lệnh bắt đầu bằng “Count”; “the chairs” chỉ ghế cần đếm.
Tổng cộng có mười hai cái ghế.|There are twelve chairs in total.|“In total” nghĩa là tổng cộng; “there are” đi với số nhiều.
Mỗi học sinh có một quyển sách.|Each student has one book.|“Each student” là chủ ngữ số ít nên dùng “has”; sau “one” dùng “book”.
''',
    "a1-06-05": '''
Tôi có thể mượn bút của bạn không?|Can I borrow your pen?|“Can I” dùng để xin phép; “borrow” là mượn từ người khác.
Được chứ, đây là bút của tôi.|Sure, here is my pen.|“Here is” dùng khi đưa một vật; “my” chỉ sở hữu.
Tôi có thể mượn bút chì không?|Can I borrow a pencil?|Sau “can” dùng động từ nguyên mẫu “borrow”; “a pencil” là một cây bút chì.
Xin lỗi, tôi chỉ có một cây.|Sorry, I only have one.|“One” thay cho “pencil” đã được nhắc; “only” nhấn mạnh số lượng.
Bạn có bút dự phòng không?|Do you have a spare pen?|“Spare” nghĩa là dự phòng; câu hỏi hiện tại đơn với “you” dùng “do”.
Có, tôi có thêm một cây.|Yes, I have an extra one.|“An extra one” là thêm một cây bút; “one” tránh lặp danh từ.
Tôi mượn trong năm phút được không?|Can I borrow it for five minutes?|“For five minutes” chỉ khoảng thời gian mượn; sau “can” dùng “borrow”.
Được, nhưng hãy trả lại nhé.|Yes, but please give it back.|“Give it back” nghĩa là trả lại; “but” nối điều kiện với lời đồng ý.
Tôi sẽ trả lại sau giờ học.|I'll give it back after class.|“I'll” là “I will”; “after class” là sau giờ học.
Bút của bạn ở đâu?|Where is your pen?|“Where” hỏi vị trí; “your pen” số ít đi với “is”.
Tôi để quên bút ở nhà.|I left my pen at home.|“Left” là quá khứ của “leave”, nói đã để quên; “at home” là ở nhà.
Vậy bạn dùng bút của tôi nhé.|Then use my pen.|“Then” nối với tình huống trước; “use” ở đầu là câu mệnh lệnh.
Cảm ơn bạn nhiều.|Thank you very much.|“Very much” đặt sau lời cảm ơn để tăng mức độ.
Bút này viết rất tốt.|This pen writes very well.|“This pen” số ít nên “write” thêm “s”; “well” là trạng từ.
Bạn có cần bút ngay không?|Do you need the pen now?|“Do” tạo câu hỏi hiện tại đơn với “you”; “now” là ngay lúc này.
Chưa, bạn cứ dùng tiếp.|Not yet, you can keep using it.|“Not yet” nghĩa là chưa; “keep using” là tiếp tục dùng.
Tôi đã dùng xong rồi.|I'm done with it.|“Be done with” nghĩa là đã dùng xong một vật.
Đây, bút của bạn đây.|Here is your pen.|“Here is” dùng khi trả hoặc đưa một vật cho người khác.
Cảm ơn bạn đã trả lại.|Thanks for giving it back.|Sau “for”, động từ “give” dùng dạng “-ing”.
Lần sau tôi sẽ mang bút của mình.|I'll bring my own pen next time.|“My own pen” nhấn mạnh bút của chính mình; “next time” là lần sau.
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
