import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-06-06": '''
Cây bút ở trên bàn.|The pen is on the desk.|“On” chỉ vị trí trên bề mặt; “the pen” là vật đã biết.
Quyển sách ở dưới bàn.|The book is under the desk.|“Under” nghĩa là ở dưới; “book” số ít đi với “is”.
Hộp bút ở trong cặp.|The pencil case is in the school bag.|“In” chỉ vị trí bên trong; “pencil case” là hộp bút.
Cục tẩy ở cạnh cây bút.|The eraser is next to the pen.|“Next to” nghĩa là ngay bên cạnh; “eraser” số ít đi với “is”.
Cái thước ở trước quyển vở.|The ruler is in front of the notebook.|“In front of” chỉ vị trí phía trước một vật khác.
Cái ghế ở sau cái bàn.|The chair is behind the desk.|“Behind” nghĩa là ở phía sau; “chair” số ít dùng “is”.
Cái bảng ở phía trước lớp.|The board is at the front of the classroom.|“At the front of” chỉ vị trí phía trước của cả căn phòng.
Đồng hồ ở trên tường.|The clock is on the wall.|“On the wall” dùng cho vật treo hoặc gắn trên tường.
Cái kéo ở trong ngăn kéo.|The scissors are in the drawer.|“Scissors” là danh từ số nhiều nên dùng “are”; “in” là bên trong.
Các quyển sách ở trên kệ.|The books are on the shelf.|“Books” số nhiều đi với “are”; “on the shelf” là trên kệ.
Cây bút màu đỏ ở bên trái.|The red pen is on the left.|“On the left” chỉ vị trí bên trái; “red” đứng trước “pen”.
Cây bút màu xanh ở bên phải.|The blue pen is on the right.|“On the right” chỉ vị trí bên phải; “blue” đứng trước danh từ.
Thước kẻ nằm giữa hai quyển sách.|The ruler is between two books.|“Between” dùng khi vật nằm giữa hai vật; “books” số nhiều sau “two”.
Trong hộp có một cục tẩy.|There is an eraser in the box.|“There is” giới thiệu một vật; “an” đứng trước “eraser”.
Trên bàn có ba cây bút chì.|There are three pencils on the desk.|“There are” dùng với ba cây bút chì; “on” chỉ vị trí.
Bạn để vở ở đâu?|Where did you put your notebook?|“Did” hỏi hành động vừa làm; sau “did” dùng “put” nguyên mẫu.
Tôi để nó trong cặp.|I put it in my bag.|“It” thay cho quyển vở; “in” chỉ bên trong cặp.
Tôi không thấy cây bút của mình.|I can't see my pen.|“Can't” là “cannot”; sau “can” dùng động từ nguyên mẫu “see”.
Hãy nhìn dưới ghế.|Look under the chair.|Câu mệnh lệnh bắt đầu bằng “Look”; “under” là phía dưới.
À, cây bút ở đó.|Oh, the pen is there.|“There” chỉ vị trí vừa tìm thấy; “the pen” là cây bút đã nói đến.
''',
    "a1-06-07": '''
Xin hãy mở sách.|Please open your book.|“Please” làm yêu cầu lịch sự; câu mệnh lệnh dùng “open” nguyên mẫu.
Hãy mở trang mười.|Turn to page ten.|“Turn to” dùng khi yêu cầu mở sách đến một trang cụ thể.
Hãy đóng sách lại.|Close your book.|Câu mệnh lệnh bắt đầu bằng động từ “close”.
Xin hãy lấy bút chì ra.|Please take out your pencil.|“Take out” nghĩa là lấy ra; “please” làm lời yêu cầu lịch sự.
Hãy cất bút mực vào cặp.|Put your pen in your bag.|“Put ... in ...” chỉ hành động đặt vật vào bên trong.
Hãy viết tên bạn.|Write your name.|Câu mệnh lệnh bắt đầu bằng “Write”; “your name” là tên người nghe.
Hãy đọc câu đầu tiên.|Read the first sentence.|“First” là số thứ tự; “the first sentence” là câu đầu xác định.
Xin hãy nghe cẩn thận.|Please listen carefully.|“Carefully” là trạng từ bổ nghĩa cho “listen”.
Hãy nói lại từ này.|Repeat this word.|“Repeat” là động từ mệnh lệnh nghĩa là nói lại.
Hãy giơ tay lên.|Raise your hand.|“Raise” ở đầu câu là mệnh lệnh; “your hand” là tay người nghe.
Hãy nhìn vào bảng.|Look at the board.|“Look” đi với giới từ “at” trước vật được nhìn.
Hãy chỉ vào bức tranh.|Point to the picture.|“Point” đi với “to” trước vật được chỉ.
Hãy đếm những cây bút.|Count the pens.|Câu mệnh lệnh dùng “Count”; “the pens” chỉ nhóm bút cụ thể.
Hãy làm việc theo cặp.|Work in pairs.|“In pairs” nghĩa là theo từng cặp hai người.
Hãy hỏi bạn bên cạnh.|Ask the person next to you.|“Next to you” nghĩa là ngồi hoặc đứng bên cạnh bạn.
Hãy trả lời câu hỏi.|Answer the question.|“Answer” là động từ mệnh lệnh; không cần giới từ trước “the question”.
Hãy kiểm tra câu trả lời.|Check your answer.|“Check” ở đầu câu yêu cầu kiểm tra; “your” chỉ câu trả lời của người nghe.
Hãy viết câu vào vở.|Write the sentence in your notebook.|“In your notebook” chỉ nơi ghi câu vào.
Hãy để bút xuống.|Put your pen down.|“Put ... down” nghĩa là đặt xuống hoặc ngừng viết.
Cảm ơn, bây giờ hãy nghỉ một chút.|Thank you. Now take a short break.|“Take a short break” là nghỉ ngắn; “now” chỉ thời điểm hiện tại.
''',
    "a1-06-08": '''
Đây là bút của tôi.|This is my pen.|“My” là tính từ sở hữu, đứng trước danh từ “pen”.
Cây bút đó là của bạn à?|Is that pen yours?|“Yours” là đại từ sở hữu, không cần danh từ theo sau.
Vâng, nó là của tôi.|Yes, it's mine.|“Mine” là đại từ sở hữu thay cho “my pen”.
Không, nó không phải của tôi.|No, it isn't mine.|“Isn't” là “is not”; “mine” chỉ sự sở hữu của người nói.
Quyển vở này của ai?|Whose notebook is this?|“Whose” hỏi chủ sở hữu; “notebook” là vật được hỏi.
Nó là của Lan.|It's Lan's.|Dấu sở hữu “'s” sau tên riêng thay cho cụm “Lan's notebook”.
Đây có phải cặp của An không?|Is this An's bag?|“An's” là sở hữu cách; câu hỏi với “be” đảo “is” lên trước.
Đúng, đây là cặp của An.|Yes, this is An's bag.|Dấu “'s” sau “An” chỉ cặp thuộc về An.
Tôi tìm thấy bút chì của bạn.|I found your pencil.|“Found” là quá khứ của “find”; “your” chỉ bút chì của người nghe.
Đây là thước của cô giáo.|This is the teacher's ruler.|“Teacher's” là sở hữu cách của một giáo viên.
Sách của chúng tôi ở trên bàn.|Our books are on the desk.|“Our” chỉ sách của chúng tôi; “books” số nhiều đi với “are”.
Những chiếc cặp của họ ở gần cửa.|Their bags are near the door.|“Their” chỉ sở hữu của họ; “bags” số nhiều dùng “are”.
Đây là hộp bút của bạn ấy.|This is her pencil case.|“Her” là tính từ sở hữu của một bạn nữ, đứng trước “pencil case”.
Đó là máy tính của anh ấy.|That is his computer.|“His” chỉ sở hữu của người nam; “that” chỉ vật ở xa hơn.
Cây bút màu đỏ thuộc về ai?|Who does the red pen belong to?|“Belong to” nghĩa là thuộc về; câu hỏi hiện tại đơn dùng “does”.
Cây bút màu đỏ thuộc về Mai.|The red pen belongs to Mai.|“The red pen” số ít nên “belong” thêm “s”; “to” nêu chủ sở hữu.
Cây bút màu xanh là của tôi.|The blue pen is mine.|“Mine” là đại từ sở hữu, đứng một mình sau “is”.
Hai quyển sách này là của chúng tôi.|These two books are ours.|“Ours” là đại từ sở hữu của “we”; “books” số nhiều dùng “are”.
Xin đừng lấy vở của tôi.|Please don't take my notebook.|“Don't + động từ nguyên mẫu” là câu mệnh lệnh phủ định.
Tôi sẽ trả sách cho bạn.|I'll give your book back.|“Give ... back” nghĩa là trả lại; “I'll” là “I will”.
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
