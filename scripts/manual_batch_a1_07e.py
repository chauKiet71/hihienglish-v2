import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-07-12": '''
Trong ảnh có ba người.|There are three people in the photo.|“There are” giới thiệu số nhiều; “people” là người ở dạng số nhiều.
Người bên trái mặc áo đỏ.|The person on the left is wearing a red shirt.|“On the left” xác định người; “is wearing” mô tả trang phục.
Áo của bạn ấy có một hình tròn trắng.|His shirt has a white circle on it.|“Has” đi với “his shirt” số ít; “on it” nêu hình in trên áo.
Người ở giữa mặc áo xanh.|The person in the middle is wearing a blue shirt.|“In the middle” chỉ vị trí giữa; “blue” đứng trước “shirt”.
Áo của cô ấy có một hình vuông vàng.|Her shirt has a yellow square on it.|“Has” nói áo có hình; “yellow” đứng trước “square”.
Người bên phải mặc áo đen.|The person on the right is wearing a black shirt.|“On the right” chỉ người bên phải; “black” chỉ màu áo.
Áo của người đó không có hình nào.|That person's shirt has no shape on it.|“No shape” nghĩa là không có hình; “person's” là sở hữu cách.
Ai mặc áo đỏ?|Who is wearing a red shirt?|“Who” hỏi người; “is wearing” nói trang phục trong ảnh.
Người đó có hình tròn trên áo.|That person has a circle on their shirt.|“Has” đi với “that person” số ít; “their” có thể chỉ một người chưa nêu giới.
Ai có hình vuông trên áo?|Who has a square on their shirt?|“Who has” hỏi người có hình; “their” có thể chỉ một người chưa nêu giới.
Người ở giữa có hình vuông.|The person in the middle has a square.|“The person” số ít nên dùng “has”; “in the middle” chỉ vị trí.
Hình trên áo người bên trái là hình gì?|What shape is on the left person's shirt?|“What shape” hỏi dạng hình; “person's” chỉ áo của người đó.
Đó là một hình tròn.|It's a circle.|“It's” là “it is”; “a circle” là hình tròn số ít.
Hình trên áo người ở giữa màu gì?|What color is the shape on the middle person's shirt?|“What color” hỏi màu; “middle person's” chỉ áo của người ở giữa.
Hình đó màu vàng.|The shape is yellow.|“The shape” chỉ hình vừa hỏi; “yellow” là tính từ.
Có bao nhiêu hình vuông trong ảnh?|How many squares are in the photo?|“How many” hỏi số lượng; “squares” là danh từ số nhiều.
Trong ảnh có một hình vuông.|There is one square in the photo.|“There is” đi với “one square” số ít.
Có bao nhiêu hình tròn trong ảnh?|How many circles are in the photo?|“Circles” số nhiều nên câu hỏi với “be” dùng “are”.
Trong ảnh có một hình tròn.|There is one circle in the photo.|“One circle” số ít nên dùng “there is”.
Hãy chọn người mặc áo có hình tròn.|Choose the person wearing a shirt with a circle.|“Wearing” rút gọn mệnh đề mô tả người; “with a circle” nêu đặc điểm áo.
''',
    "a1-07-13": '''
Bạn thích hình tròn hay hình vuông?|Do you like circles or squares?|“Or” đưa ra hai lựa chọn; danh từ số nhiều chỉ các hình nói chung.
Tôi thích hình tròn hơn.|I prefer circles.|“Prefer” diễn tả thích hơn trong các lựa chọn đã nêu.
Bạn thích màu gì?|What color do you like?|“What color” hỏi màu; “do” tạo câu hỏi với “you”.
Tôi thích màu xanh dương.|I like blue.|Tên màu có thể đứng một mình sau “like”.
Hãy tìm hình tròn màu xanh.|Find the blue circle.|“Blue” đứng trước “circle”; “find” là mệnh lệnh.
Hình tròn xanh ở đâu?|Where is the blue circle?|“Where” hỏi vị trí; “blue circle” số ít đi với “is”.
Nó ở bên trái.|It's on the left.|“It's” là “it is”; “on the left” chỉ vị trí.
Bạn có thấy hình vuông màu đỏ không?|Can you see the red square?|Sau “can” dùng “see” nguyên mẫu; “red” đứng trước “square”.
Có, nó ở giữa.|Yes, it's in the middle.|“In the middle” chỉ vị trí ở giữa; “it” thay cho hình vuông.
Bạn chọn hình nào?|Which shape do you choose?|“Which” hỏi lựa chọn; “do” tạo câu hỏi hiện tại đơn.
Tôi chọn hình tròn xanh.|I choose the blue circle.|“The blue circle” là hình cụ thể trong các lựa chọn.
Vì sao bạn chọn hình đó?|Why do you choose that shape?|“Why” hỏi lý do; “that shape” chỉ hình vừa chọn.
Vì tôi thích màu xanh.|Because I like blue.|“Because” nêu lý do; “blue” là tên màu.
Bạn muốn hình lớn hay hình nhỏ?|Do you want a big shape or a small one?|“One” thay cho “shape” ở vế thứ hai để tránh lặp.
Tôi muốn hình nhỏ.|I want a small one.|“A small one” thay cho một hình nhỏ đã được nói tới.
Hình nào sáng màu hơn?|Which shape is lighter?|“Lighter” là so sánh hơn về sắc độ; “which shape” hỏi chọn một hình.
Hình tròn sáng màu hơn.|The circle is lighter.|“The circle” là hình đã biết; “lighter” nêu sắc độ nhạt hơn.
Bạn thích hình vuông đỏ này không?|Do you like this red square?|“This” chỉ hình ở gần; “red” đứng trước “square”.
Không, tôi thích hình vuông vàng hơn.|No, I prefer the yellow square.|“Prefer” diễn tả thích hơn; “yellow” đứng trước “square”.
Chúng ta chọn hai hình khác nhau.|We choose different shapes.|“Different” đứng trước danh từ số nhiều “shapes”; “we” dùng “choose”.
''',
    "a1-07-14": '''
Quả táo này màu đỏ.|This apple is red.|“This apple” số ít đi với “is”; “red” là màu đỏ.
Quả táo kia màu xanh.|That apple is green.|“That” chỉ quả ở xa hơn; “green” là xanh lá.
Quả nào đỏ hơn?|Which apple is redder?|“Redder” là so sánh hơn của “red”, gấp đôi chữ d khi thêm “-er”.
Quả táo này đỏ hơn.|This apple is redder.|“Redder” so sánh sắc đỏ của quả này với quả khác đã biết.
Lá cây này màu xanh lá nhạt.|This leaf is light green.|“Light green” là xanh lá nhạt; “leaf” là danh từ số ít.
Lá kia màu xanh lá đậm.|That leaf is dark green.|“Dark green” là xanh lá đậm; “that” chỉ lá ở xa hơn.
Lá nào có màu đậm hơn?|Which leaf is darker?|“Darker” là dạng so sánh hơn của “dark”.
Lá kia đậm màu hơn.|That leaf is darker.|“That leaf” số ít dùng “is”; “darker” là đậm hơn.
Bầu trời hôm nay màu xanh nhạt.|The sky is light blue today.|“Light blue” nêu sắc độ; “today” chỉ hôm nay.
Chiếc áo của tôi có màu xanh đậm.|My shirt is dark blue.|“Dark blue” là xanh dương đậm; “my” chỉ sở hữu.
Áo và trời có cùng màu không?|Are the shirt and the sky the same color?|Hai vật nối bằng “and” nên câu hỏi dùng “are”.
Không, áo có màu đậm hơn.|No, the shirt is darker.|“No” bác bỏ ý cùng màu; “darker” là so sánh hơn.
Tuyết trong tranh màu trắng.|The snow in the picture is white.|“Snow” không đếm được nên dùng “is”; “in the picture” nêu bối cảnh.
Đám mây trong tranh màu xám.|The cloud in the picture is grey.|“The cloud” số ít đi với “is”; “grey” là xám.
Vật nào sáng màu hơn?|Which one is lighter?|“One” thay cho vật đã biết; “lighter” là nhạt màu hơn.
Tuyết sáng màu hơn.|The snow is lighter.|“Snow” số ít về ngữ pháp; “lighter” so sánh sắc độ.
Chiếc cốc màu cam ở cạnh quả cam.|The orange cup is next to the orange.|“Orange” đầu là tính từ màu; “the orange” sau là danh từ quả cam.
Hai vật đó có cùng màu cam.|Both objects are orange.|“Both” nói cả hai vật; “objects” số nhiều đi với “are”.
Hãy viết màu của chiếc cốc.|Write the color of the cup.|“Write” là mệnh lệnh; “of the cup” xác định màu thuộc về vật nào.
Chiếc cốc màu cam, nhưng cái đĩa màu vàng.|The cup is orange, but the plate is yellow.|“But” nối hai mệnh đề có màu khác nhau.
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
