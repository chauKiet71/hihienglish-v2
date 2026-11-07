import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-06-09": '''
Đây là cặp sách của tôi.|This is my school bag.|“This is” dùng để giới thiệu; “my” chỉ cặp thuộc về tôi.
Cặp của tôi màu xanh dương.|My bag is blue.|“Blue” là tính từ chỉ màu đứng sau “is”.
Cặp của tôi khá lớn.|My bag is quite big.|“Quite” đứng trước tính từ “big” để chỉ mức độ khá.
Cặp của tôi không nặng.|My bag isn't heavy.|“Isn't” là “is not”; “heavy” là tính từ mô tả trọng lượng.
Cặp có hai ngăn.|The bag has two compartments.|“The bag” số ít nên dùng “has”; “compartments” số nhiều sau “two”.
Ngăn trước nhỏ.|The front pocket is small.|“Front” đứng trước “pocket” để chỉ ngăn phía trước.
Ngăn chính rất rộng.|The main compartment is very roomy.|“Very” tăng mức độ của tính từ “roomy”, nghĩa là rộng chỗ.
Tôi để sách trong ngăn chính.|I keep my books in the main compartment.|“In” chỉ vị trí bên trong; “keep” là cất hoặc để.
Hộp bút ở ngăn trước.|The pencil case is in the front pocket.|“In” chỉ vị trí bên trong; “the front pocket” là ngăn phía trước.
Cặp có một dây kéo màu đen.|The bag has a black zip.|“Black” đứng trước “zip”; “a” dùng với danh từ đếm được số ít.
Tôi có một móc khóa trên cặp.|I have a key ring on my bag.|“On my bag” chỉ vị trí gắn trên cặp; “a key ring” là một móc khóa.
Móc khóa đó hình ngôi sao.|The key ring is shaped like a star.|“Shaped like” nghĩa là có hình dạng giống; “a star” là một ngôi sao.
Tôi mang cặp đến trường mỗi ngày.|I take my bag to school every day.|“Every day” chỉ thói quen; “take ... to school” là mang đến trường.
Cặp của tôi mới.|My bag is new.|“New” là tính từ đứng sau “is” để nói cặp còn mới.
Cặp của bạn tôi màu đỏ.|My friend's bag is red.|“Friend's” là sở hữu cách; “red” là màu đỏ.
Cặp của bạn ấy nhỏ hơn cặp tôi.|Her bag is smaller than mine.|“Smaller than” là so sánh hơn; “mine” thay cho “my bag”.
Cặp tôi có nhiều sách.|My bag has many books in it.|“Has” đi với “my bag” số ít; “in it” nhấn mạnh sách ở bên trong.
Hôm nay cặp của tôi nặng.|My bag is heavy today.|“Today” chỉ hôm nay; “heavy” là tính từ sau “is”.
Tôi cần lấy bớt một quyển sách ra.|I need to take one book out.|“Need to + động từ nguyên mẫu” diễn tả việc cần làm; “take out” là lấy ra.
Bây giờ cặp nhẹ hơn.|Now my bag is lighter.|“Lighter” là dạng so sánh hơn của “light” khi nói ít nặng hơn.
''',
    "a1-06-10": '''
Tôi đã chuẩn bị cặp chưa?|Is my bag ready?|Câu hỏi với “be” đảo “is” lên trước “my bag”; “ready” là sẵn sàng.
Tôi cần mang sách giáo khoa.|I need to bring my textbook.|“Need to + động từ nguyên mẫu” diễn tả việc cần làm.
Sách giáo khoa ở trong cặp.|The textbook is in my bag.|“In” chỉ vị trí bên trong cặp.
Tôi cần mang hai quyển vở.|I need to bring two notebooks.|Sau số “two”, danh từ “notebook” dùng số nhiều.
Hai quyển vở đã ở trong cặp.|The two notebooks are in my bag.|“Notebooks” số nhiều nên dùng “are”.
Tôi có bút mực chưa?|Do I have a pen?|Câu hỏi hiện tại đơn với “I” dùng trợ động từ “do”.
Vâng, tôi có một cây bút mực.|Yes, I have a pen.|“A pen” là danh từ đếm được số ít; “yes” xác nhận.
Tôi có bút chì chưa?|Do I have a pencil?|“Do” tạo câu hỏi với “I”; “a pencil” là một cây bút chì.
Chưa, bút chì ở trên bàn.|No, the pencil is on the desk.|“No” trả lời phủ định; “on” chỉ vị trí trên bàn.
Tôi sẽ bỏ bút chì vào cặp.|I'll put the pencil in my bag.|“I'll” là “I will”; “put ... in ...” là đặt vào bên trong.
Tôi có cục tẩy chưa?|Do I have an eraser?|“An” đứng trước âm nguyên âm đầu của “eraser”.
Cục tẩy ở trong hộp bút.|The eraser is in the pencil case.|“In” chỉ vị trí trong hộp bút; “the eraser” là vật đã nhắc.
Thước kẻ của tôi đâu?|Where is my ruler?|“Where” hỏi vị trí; “my ruler” số ít đi với “is”.
Thước kẻ ở cạnh hộp bút.|The ruler is next to the pencil case.|“Next to” nghĩa là ngay bên cạnh.
Tôi cần mang kéo không?|Do I need to bring scissors?|Câu hỏi với “I” dùng “do”; “scissors” là danh từ số nhiều.
Không, hôm nay tôi không cần kéo.|No, I don't need scissors today.|“Don't need” phủ định hiện tại đơn với “I”.
Tôi đã có mọi thứ cho lớp học.|I have everything for class.|“Everything” nghĩa là mọi thứ; “for class” nêu mục đích.
Hãy kiểm tra cặp một lần nữa.|Check the bag one more time.|Câu mệnh lệnh bắt đầu bằng “Check”; “one more time” là thêm một lần.
Tôi không quên gì cả.|I haven't forgotten anything.|“Haven't forgotten” nói đến kết quả hiện tại là không bỏ quên thứ gì.
Bây giờ tôi có thể đi học.|Now I can go to school.|Sau “can” dùng động từ nguyên mẫu “go”; “now” chỉ lúc này.
''',
    "a1-06-11": '''
Người nói đang cầm vật gì?|What is the speaker holding?|“What” hỏi đồ vật; hiện tại tiếp diễn “is holding” nói hành động đang diễn ra.
Người nói đang cầm một cây bút.|The speaker is holding a pen.|“Is holding” mô tả hành động lúc nói; “a pen” là một cây bút.
Đó là bút mực hay bút chì?|Is it a pen or a pencil?|“Or” đưa ra hai lựa chọn; câu hỏi với “be” bắt đầu bằng “is”.
Đó là một cây bút chì.|It's a pencil.|“It's” là “it is”; “a pencil” là một cây bút chì.
Tôi nghe thấy từ “notebook”.|I hear the word “notebook”.|“Hear” nói về từ nghe được; “notebook” là quyển vở.
Vật đó là một quyển vở.|That object is a notebook.|“That object” số ít dùng “is”; “a notebook” nêu tên vật.
Người nói hỏi: “Đây là cái gì?”|The speaker asks, “What is this?”|“Asks” đi với chủ ngữ số ít; dấu ngoặc kép đánh dấu lời nói trực tiếp.
Bạn ấy trả lời: “Đây là một cái thước.”|She answers, “This is a ruler.”|“Answers” đi với “she”; câu trong ngoặc kép là lời đáp trực tiếp.
Cái thước ở đâu?|Where is the ruler?|“Where” hỏi vị trí; “the ruler” số ít đi với “is”.
Cái thước ở trên bàn.|The ruler is on the desk.|“On” chỉ vị trí trên bề mặt bàn.
Tôi nghe thấy từ “eraser”.|I hear the word “eraser”.|“Eraser” là cục tẩy; “the word” xác định từ nghe được.
Cục tẩy ở trong cặp.|The eraser is in the bag.|“In” chỉ vị trí bên trong; “the eraser” là vật đã biết.
Có bao nhiêu quyển sách?|How many books are there?|“How many” hỏi số lượng; “books” là danh từ số nhiều.
Có hai quyển sách.|There are two books.|“There are” dùng với danh từ số nhiều “books”.
Người nói có một hộp bút không?|Does the speaker have a pencil case?|“The speaker” số ít nên câu hỏi hiện tại đơn dùng “does”.
Có, bạn ấy có một hộp bút.|Yes, she has a pencil case.|“She” đi với “has”; “a pencil case” là một hộp bút.
Hộp bút màu gì?|What color is the pencil case?|“What color” hỏi màu; “pencil case” số ít dùng “is”.
Hộp bút màu xanh dương.|The pencil case is blue.|“Blue” là tính từ màu sắc đứng sau “is”.
Hãy chọn đồ vật bạn nghe thấy.|Choose the object you hear.|Câu mệnh lệnh bắt đầu bằng “Choose”; “you hear” xác định đồ vật cần chọn.
Tôi chọn bút chì.|I choose the pencil.|“The pencil” chỉ bút chì được nhận diện trong tình huống.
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
