import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-06-12": '''
Trên bàn có ba cây bút.|There are three pens on the desk.|“There are” dùng với danh từ số nhiều “pens”; “on” chỉ vị trí.
Hai cây bút màu xanh dương.|Two pens are blue.|“Two pens” số nhiều nên dùng “are”; “blue” là tính từ màu sắc.
Cây bút còn lại màu đỏ.|The other pen is red.|“The other pen” chỉ cây bút còn lại; chủ ngữ số ít dùng “is”.
Có bao nhiêu cây bút màu xanh?|How many blue pens are there?|“How many” hỏi số lượng; “blue” đứng trước danh từ số nhiều “pens”.
Có hai cây bút màu xanh.|There are two blue pens.|“There are” đi với “two blue pens”; màu đứng trước danh từ.
Trong cặp có bốn quyển vở.|There are four notebooks in the bag.|“In the bag” chỉ vị trí bên trong; “notebooks” số nhiều.
Một quyển vở màu vàng.|One notebook is yellow.|Sau “one”, danh từ “notebook” dùng số ít và đi với “is”.
Ba quyển vở màu trắng.|Three notebooks are white.|“Notebooks” số nhiều đi với “are”; “white” đứng sau động từ.
Có bao nhiêu quyển vở màu trắng?|How many white notebooks are there?|“How many” hỏi số lượng đồ vật đếm được; “notebooks” số nhiều.
Có ba quyển vở màu trắng.|There are three white notebooks.|“White” đứng trước danh từ “notebooks”; “there are” dùng với số nhiều.
Trên kệ có năm quyển sách.|There are five books on the shelf.|“There are” giới thiệu số lượng; “on the shelf” chỉ vị trí.
Hai quyển sách có bìa màu xanh lá.|Two books have green covers.|“Two books” số nhiều dùng “have”; “covers” cũng số nhiều.
Ba quyển sách có bìa màu đen.|Three books have black covers.|“Black” đứng trước “covers”; chủ ngữ số nhiều dùng “have”.
Quyển sách nào có bìa màu xanh lá?|Which book has a green cover?|“Which book” hỏi chọn một cuốn; chủ ngữ số ít dùng “has”.
Có một quyển sách màu cam trên bàn.|There is an orange book on the desk.|“There is” dùng với một cuốn; “an” đứng trước âm nguyên âm của “orange”.
Trong hộp có hai cục tẩy màu hồng.|There are two pink erasers in the box.|“There are” dùng với số nhiều; “pink” đứng trước “erasers”.
Hộp đó có cục tẩy màu xanh không?|Are there any blue erasers in that box?|“Any” thường dùng trong câu hỏi số lượng không xác định.
Không, trong hộp không có cục tẩy màu xanh.|No, there are no blue erasers in the box.|“No” đứng trước danh từ số nhiều “erasers” để nói không có.
Tổng cộng có mười lăm đồ vật.|There are fifteen objects in total.|“In total” nghĩa là tổng cộng; “objects” số nhiều sau “fifteen”.
Hãy đếm lại các đồ vật màu đỏ.|Count the red objects again.|Câu mệnh lệnh bắt đầu bằng “Count”; “again” yêu cầu đếm lại.
''',
    "a1-06-13": '''
Tôi có thể mượn bút không?|Can I borrow a pen?|“Can I” xin phép; “borrow” nghĩa là mượn tạm.
Được, cây bút ở trên bàn.|Sure, the pen is on the desk.|“On” chỉ vị trí trên mặt bàn; “the pen” là cây bút được nói tới.
Cây bút nào?|Which pen?|“Which” hỏi chọn một vật trong nhóm đã biết; câu đáp ngắn phù hợp hội thoại.
Cây bút màu xanh.|The blue pen.|“Blue” đứng trước “pen” để phân biệt cây bút cần lấy.
Tôi không thấy nó.|I can't see it.|“Can't” là “cannot”; “it” thay cho cây bút.
Nó ở cạnh quyển vở.|It's next to the notebook.|“Next to” nghĩa là bên cạnh; “it's” là “it is”.
Tôi thấy rồi, cảm ơn bạn.|I see it now, thank you.|“Now” diễn tả đã nhìn thấy lúc này; “thank you” bày tỏ cảm ơn.
Bạn dùng bút trong bao lâu?|How long do you need the pen?|“How long” hỏi khoảng thời gian; câu hỏi với “you” dùng “do”.
Tôi chỉ cần trong năm phút.|I only need it for five minutes.|“For five minutes” chỉ khoảng thời gian; “it” thay cho bút.
Được, bạn cứ dùng đi.|Sure, you can use it.|Sau “can” dùng động từ nguyên mẫu “use”.
Tôi có thể mượn thêm cục tẩy không?|Can I borrow an eraser too?|“An” đứng trước âm nguyên âm của “eraser”; “too” nghĩa là cũng.
Cục tẩy ở trong hộp bút.|The eraser is in the pencil case.|“In” chỉ vị trí bên trong hộp bút.
Hộp bút ở đâu?|Where is the pencil case?|“Where” hỏi vị trí; “pencil case” số ít đi với “is”.
Nó ở dưới ghế.|It's under the chair.|“Under” nghĩa là ở dưới; “it” thay cho hộp bút.
Tôi tìm thấy cục tẩy rồi.|I found the eraser.|“Found” là quá khứ của “find”, nói việc vừa tìm thấy.
Tôi đã dùng xong bút.|I'm done with the pen.|“Be done with” nghĩa là dùng xong một vật.
Đây, tôi trả bút cho bạn.|Here, I'm giving your pen back.|“Give ... back” nghĩa là trả lại; hiện tại tiếp diễn chỉ việc đang đưa trả.
Cảm ơn bạn đã trả bút.|Thanks for giving it back.|Sau “for”, động từ “give” chuyển thành “giving”.
Bạn có muốn lấy lại cục tẩy không?|Do you want your eraser back?|“Want ... back” hỏi có muốn nhận lại vật không; “do” tạo câu hỏi.
Có, xin hãy để nó trên bàn.|Yes, please put it on the desk.|“Put ... on ...” là đặt lên bề mặt; “please” làm lời yêu cầu lịch sự.
''',
    "a1-06-14": '''
Xin hãy mở vở của bạn.|Please open your notebook.|Câu mệnh lệnh dùng động từ “open”; “please” làm yêu cầu lịch sự.
Hãy viết tên ở đầu trang.|Write your name at the top of the page.|“At the top of” chỉ vị trí đầu trang.
Đây là cây bút của tôi.|This is my pen.|“My” đứng trước “pen” để chỉ sở hữu.
Cây bút kia là của Mai.|That pen is Mai's.|“Mai's” là sở hữu cách, thay cho “Mai's pen”.
Hãy đưa bút của Mai cho bạn ấy.|Give Mai her pen.|“Give + người + vật” diễn tả đưa vật cho người nhận.
Xin hãy đặt thước lên bàn.|Please put the ruler on the desk.|“Put ... on ...” nghĩa là đặt lên bề mặt.
Cái thước này là của ai?|Whose ruler is this?|“Whose” hỏi chủ sở hữu; “ruler” là vật được hỏi.
Cái thước đó là của tôi.|That ruler is mine.|“Mine” là đại từ sở hữu, không cần danh từ theo sau.
Hãy cất cặp của bạn dưới ghế.|Put your bag under the chair.|“Under” chỉ vị trí phía dưới; “your” chỉ cặp của người nghe.
Quyển sách này là của bạn phải không?|Is this book yours?|“Yours” là đại từ sở hữu; câu hỏi với “be” bắt đầu bằng “is”.
Vâng, đó là sách của tôi.|Yes, that is my book.|“My” là tính từ sở hữu đứng trước “book”.
Xin hãy đọc trang đầu tiên.|Please read the first page.|“First” là số thứ tự; “the first page” là trang đầu xác định.
Hãy chỉ vào bức tranh của An.|Point to An's picture.|“An's” chỉ bức tranh thuộc về An; “point to” là chỉ vào.
Đây là bức tranh của An.|This is An's picture.|Dấu sở hữu “'s” sau tên riêng diễn tả chủ sở hữu.
Hãy kiểm tra câu trả lời của bạn.|Check your answer.|“Your” chỉ câu trả lời của người nghe; “check” ở đầu là mệnh lệnh.
Câu trả lời của tôi ở trang hai.|My answer is on page two.|“On page two” chỉ vị trí được viết trên trang hai.
Xin hãy đưa vở cho cô giáo.|Please give your notebook to the teacher.|“Give ... to ...” nêu vật và người nhận; “please” làm câu lịch sự.
Cuốn vở đó là của Lan.|That notebook is Lan's.|“Lan's” là sở hữu cách đứng một mình vì “notebook” đã được nêu.
Hãy lấy lại đồ của mình.|Take your things back.|“Take ... back” là lấy lại; “your things” chỉ đồ của người nghe.
Cảm ơn, tôi đã lấy lại bút của mình.|Thanks, I have my pen back.|“Have ... back” diễn tả đã nhận lại vật; “my” chỉ sở hữu.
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
