import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-06-15": '''
Cặp sách của bạn màu gì?|What color is your school bag?|“What color” hỏi màu; “your school bag” số ít đi với “is”.
Cặp của tôi màu xanh dương.|My bag is blue.|“Blue” là tính từ chỉ màu đứng sau “is”.
Cặp có mấy ngăn?|How many compartments does it have?|“How many” hỏi số lượng; “does” dùng với chủ ngữ số ít “it”.
Cặp có hai ngăn.|It has two compartments.|“It” thay cho cặp; “has” đi với chủ ngữ số ít.
Ngăn trước có gì?|What is in the front pocket?|“What” hỏi vật bên trong; “in” chỉ vị trí trong ngăn.
Hộp bút của tôi ở đó.|My pencil case is there.|“There” chỉ vị trí vừa nói; “pencil case” số ít dùng “is”.
Sách giáo khoa ở đâu?|Where is your textbook?|“Where” hỏi vị trí; “your textbook” số ít đi với “is”.
Nó ở trong ngăn chính.|It's in the main compartment.|“It's” là “it is”; “in” chỉ vị trí bên trong.
Bạn có mang vở không?|Did you bring your notebook?|“Did” hỏi việc đã làm; sau “did” dùng “bring” nguyên mẫu.
Có, vở ở trong cặp.|Yes, it's in my bag.|“It's” thay cho quyển vở; “in” chỉ bên trong cặp.
Bạn có bút mực không?|Do you have a pen?|“Do” tạo câu hỏi hiện tại đơn với “you”.
Tôi có hai cây bút mực.|I have two pens.|Sau “two”, danh từ “pen” dùng dạng số nhiều “pens”.
Bạn có mang cục tẩy không?|Did you bring an eraser?|“An” đứng trước âm nguyên âm đầu của “eraser”; “did” hỏi quá khứ.
Chưa, tôi quên cục tẩy.|No, I forgot my eraser.|“Forgot” là quá khứ của “forget”, diễn tả đã quên mang.
Bạn có thể dùng cục tẩy của tôi.|You can use my eraser.|Sau “can” dùng động từ nguyên mẫu “use”; “my” chỉ sở hữu.
Cảm ơn, tôi sẽ trả lại sau.|Thanks, I'll give it back later.|“Give it back” nghĩa là trả lại; “later” chỉ sau này.
Bạn đã có đủ đồ chưa?|Do you have everything you need?|“Everything you need” nghĩa là mọi thứ bạn cần; “do” dùng với “you”.
Rồi, tôi đã có đủ.|Yes, I have everything.|“Everything” nghĩa là mọi thứ; câu đáp xác nhận đã đủ đồ.
Giờ học sắp bắt đầu.|Class is about to start.|“Be about to + động từ nguyên mẫu” diễn tả việc sắp xảy ra.
Hãy đóng cặp và ngồi xuống.|Close your bag and sit down.|Hai mệnh lệnh “close” và “sit” được nối bằng “and”.
''',
    "a1-07-01": '''
Màu này là màu đỏ.|This color is red.|“This color” là chủ ngữ số ít nên dùng “is”; “red” là tính từ màu sắc.
Quả táo màu đỏ.|The apple is red.|“Red” đứng sau “is” để mô tả quả táo.
Màu kia là màu xanh dương.|That color is blue.|“That” chỉ màu ở xa hơn; “blue” là màu xanh dương.
Bầu trời màu xanh dương.|The sky is blue.|“The sky” là chủ ngữ số ít nên đi với “is”.
Lá cây màu xanh lá.|The leaves are green.|“Leaves” là số nhiều của “leaf” nên dùng “are”.
Quả chuối này màu vàng.|This banana is yellow.|“This banana” số ít đi với “is”; “yellow” chỉ màu vàng.
Túi của tôi màu đen.|My bag is black.|“My” chỉ sở hữu; “black” là màu đen.
Áo của bạn màu trắng.|Your shirt is white.|“Your shirt” là chủ ngữ số ít nên dùng “is”.
Con mèo đó màu xám.|That cat is grey.|“That” chỉ con mèo ở xa hơn; “grey” là màu xám.
Chiếc bàn màu nâu.|The table is brown.|“Brown” là tính từ chỉ màu đứng sau động từ “is”.
Bông hoa màu hồng.|The flower is pink.|“Pink” nghĩa là màu hồng; “the flower” số ít dùng “is”.
Cây bút màu tím ở đây.|The purple pen is here.|Tính từ “purple” đứng trước danh từ “pen”.
Quả cam có màu cam.|The orange is orange.|“Orange” thứ nhất là danh từ quả cam; thứ hai là tính từ chỉ màu.
Tôi thích màu xanh lá.|I like green.|Tên màu có thể đứng một mình sau “like”.
Bạn thích màu gì?|What color do you like?|“What color” hỏi màu yêu thích; “do” tạo câu hỏi với “you”.
Màu tôi thích nhất là màu đỏ.|My favorite color is red.|“My favorite color” số ít nên đi với “is”.
Bạn muốn cây bút màu xanh hay màu đen?|Do you want the blue pen or the black pen?|“Or” đưa ra hai lựa chọn; tính từ màu đứng trước “pen”.
Tôi muốn cây bút màu đen.|I want the black pen.|“The black pen” chỉ cây bút cụ thể trong các lựa chọn.
Hai chiếc cốc này cùng màu.|These two cups are the same color.|“These two cups” số nhiều đi với “are”; “the same color” là cùng màu.
Các màu trong tranh rất đẹp.|The colors in the picture are beautiful.|“Colors” số nhiều nên dùng “are”; “in the picture” chỉ vị trí.
''',
    "a1-07-02": '''
Đây là màu xanh dương nhạt.|This is light blue.|“Light” đứng trước tên màu để chỉ sắc độ nhạt.
Kia là màu xanh dương đậm.|That is dark blue.|“Dark” đứng trước tên màu để chỉ sắc độ đậm hoặc tối.
Áo của tôi màu xanh nhạt.|My shirt is light blue.|“Light blue” là cụm màu đứng sau “is”.
Áo của bạn màu xanh đậm.|Your shirt is dark blue.|“Dark blue” mô tả sắc xanh đậm của áo.
Chiếc cốc này màu hồng nhạt.|This cup is light pink.|“Light pink” là màu hồng nhạt; “this cup” số ít dùng “is”.
Chiếc cốc kia màu hồng đậm.|That cup is dark pink.|“That” chỉ chiếc cốc ở xa hơn; “dark pink” là hồng đậm.
Tường phòng tôi màu vàng nhạt.|My room's walls are light yellow.|“Walls” số nhiều nên dùng “are”; “light yellow” là vàng nhạt.
Cánh cửa màu nâu đậm.|The door is dark brown.|“Dark” bổ nghĩa cho màu “brown”, không phải danh từ “door”.
Bầu trời hôm nay xanh nhạt.|The sky is light blue today.|“Today” chỉ thời điểm hiện tại; “light blue” nêu sắc độ.
Bầu trời buổi tối xanh đậm.|The evening sky is dark blue.|“Evening” bổ nghĩa cho “sky”; “dark blue” là xanh đậm.
Cái nào có màu nhạt hơn?|Which one is lighter?|“Lighter” là so sánh hơn của “light” khi nói về màu sắc.
Cái này nhạt hơn.|This one is lighter.|“One” thay cho vật đã nhắc; “lighter” diễn tả sắc độ nhạt hơn.
Cái nào có màu đậm hơn?|Which one is darker?|“Darker” là so sánh hơn của “dark”.
Cái kia đậm hơn.|That one is darker.|“That one” chỉ vật ở xa hơn; “darker” là đậm hơn.
Tôi thích màu xanh lá nhạt.|I like light green.|“Light” đứng trước “green” để tạo tên sắc xanh lá nhạt.
Bạn ấy thích màu xanh lá đậm.|She likes dark green.|“She” làm “like” thêm “s”; “dark green” là xanh lá đậm.
Hai chiếc áo cùng màu xanh nhưng khác sắc độ.|The two shirts are both blue, but in different shades.|“Both” chỉ cả hai; “but” nối ý giống màu và khác sắc độ.
Chiếc áo bên trái nhạt hơn.|The shirt on the left is lighter.|“On the left” xác định áo; “lighter” chỉ sắc độ nhạt hơn.
Chiếc áo bên phải đậm hơn.|The shirt on the right is darker.|“On the right” xác định áo; “darker” là sắc độ đậm hơn.
Hãy chọn màu nhạt cho bức tường.|Choose a light color for the wall.|“Light” đứng trước danh từ “color”; câu mệnh lệnh bắt đầu bằng “Choose”.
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
