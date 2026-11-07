import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-07-06": '''
Màu bạn thích nhất là màu gì?|What is your favorite color?|“What” hỏi thông tin; “your favorite color” số ít dùng “is”.
Màu tôi thích nhất là màu xanh dương.|My favorite color is blue.|“My favorite color” là chủ ngữ số ít nên đi với “is”.
Bạn có thích màu đỏ không?|Do you like red?|“Do” tạo câu hỏi hiện tại đơn với “you”; tên màu đứng một mình sau “like”.
Có, tôi rất thích màu đỏ.|Yes, I like red very much.|“Very much” đặt cuối câu để nhấn mạnh mức độ yêu thích.
Bạn thích màu xanh lá hay màu vàng?|Do you prefer green or yellow?|“Or” đưa ra hai màu để chọn; “prefer” là thích hơn.
Tôi thích màu xanh lá hơn.|I prefer green.|“Prefer” diễn tả lựa chọn được thích hơn khi đã có hai màu.
Tại sao bạn thích màu xanh lá?|Why do you like green?|“Why” hỏi lý do; “do” tạo câu hỏi với “you”.
Vì màu đó làm tôi nghĩ đến cây cối.|Because it makes me think of trees.|“Because” nêu lý do; “it” chỉ màu xanh lá.
Bạn thích màu sáng hay màu tối?|Do you like light or dark colors?|“Light” và “dark” đứng trước “colors” để chỉ sắc độ.
Tôi thích màu sáng.|I like light colors.|“Colors” số nhiều nói các màu nói chung; “light” đứng trước danh từ.
Em gái bạn thích màu gì?|What color does your younger sister like?|“Your younger sister” số ít nên câu hỏi dùng “does”.
Em gái tôi thích màu hồng.|My younger sister likes pink.|Chủ ngữ số ít làm “like” thêm “s”; “pink” là màu hồng.
Mẹ bạn thích màu tím không?|Does your mother like purple?|Câu hỏi hiện tại đơn với “your mother” dùng “does”.
Không, mẹ tôi thích màu xanh dương.|No, my mother likes blue.|“No” bác bỏ màu được hỏi; “likes” đi với “my mother”.
Bạn thường chọn quần áo màu gì?|What color clothes do you usually choose?|“Usually” hỏi thói quen; “clothes” là danh từ số nhiều.
Tôi thường chọn màu đen.|I usually choose black.|“Usually” đứng trước động từ thường “choose”.
Màu nào hợp với bạn?|Which color suits you?|“Suits” đi với chủ ngữ số ít “which color”, nghĩa là hợp với bạn.
Tôi nghĩ màu xanh dương hợp với tôi.|I think blue suits me.|“Suits” đi với chủ ngữ số ít “blue”; “me” là tân ngữ.
Chúng ta có cùng màu yêu thích.|We have the same favorite color.|“The same” diễn tả giống nhau; “we” dùng “have”.
Thật vui vì cả hai đều thích màu xanh dương.|It's nice that we both like blue.|“Both” nhấn mạnh hai người cùng thích; “we” dùng “like”.
''',
    "a1-07-07": '''
Hãy chọn quả bóng màu đỏ.|Choose the red ball.|“Red” đứng trước danh từ “ball”; câu mệnh lệnh bắt đầu bằng “Choose”.
Quả bóng đỏ ở bên trái.|The red ball is on the left.|“On the left” chỉ vị trí bên trái của quả bóng.
Hãy tìm chiếc hộp màu xanh.|Find the blue box.|“Blue” bổ nghĩa cho “box”; “find” là động từ mệnh lệnh.
Chiếc hộp xanh ở dưới bàn.|The blue box is under the table.|“Under” chỉ vị trí phía dưới bàn.
Tôi muốn chiếc cốc cao màu vàng.|I want the tall yellow cup.|“Tall” và “yellow” đều đứng trước danh từ “cup” để mô tả.
Chiếc cốc thấp màu vàng ở đâu?|Where is the short yellow cup?|“Where” hỏi vị trí; “short yellow cup” mô tả chiếc cốc cần tìm.
Hãy chọn hình tròn màu tím.|Choose the purple circle.|“Purple” đứng trước “circle”; “choose” yêu cầu chọn.
Hình tròn màu tím ở giữa.|The purple circle is in the middle.|“In the middle” chỉ vị trí ở giữa.
Đừng chọn hình vuông màu tím.|Don't choose the purple square.|“Don't + động từ nguyên mẫu” là mệnh lệnh phủ định.
Hãy lấy cây bút dài màu xanh lá.|Take the long green pen.|Hai tính từ “long” và “green” đứng trước “pen”.
Cây bút ngắn màu xanh lá là của tôi.|The short green pen is mine.|“Mine” là đại từ sở hữu, đứng một mình sau “is”.
Hãy chỉ vào chiếc túi tròn màu hồng.|Point to the round pink bag.|“Point to” là chỉ vào; tính từ hình dạng và màu đứng trước “bag”.
Chiếc túi hình vuông màu đen ở đây.|The square black bag is here.|“Square” chỉ hình dạng, “black” chỉ màu; cả hai đứng trước “bag”.
Vật nào vừa nhỏ vừa màu trắng?|Which object is small and white?|“And” nối hai tính từ mô tả cùng một vật.
Cục tẩy nhỏ màu trắng ở trên bàn.|The small white eraser is on the desk.|“Small” và “white” đứng trước “eraser”; “on” chỉ vị trí.
Hãy chọn quyển sách có bìa màu cam.|Choose the book with the orange cover.|“With” nêu đặc điểm nhận diện của quyển sách.
Quyển sách đó ở cạnh cửa sổ.|That book is next to the window.|“Next to” nghĩa là ngay bên cạnh.
Chiếc áo nào có màu xanh nhạt?|Which shirt is light blue?|“Which shirt” hỏi chọn một chiếc; “light blue” chỉ sắc độ.
Tôi chọn chiếc áo xanh nhạt.|I choose the light blue shirt.|“Light blue” đứng trước “shirt” để xác định chiếc áo.
Bạn đã chọn đúng đồ vật.|You chose the correct object.|“Chose” là quá khứ của “choose”; “correct” đứng trước “object”.
''',
    "a1-07-08": '''
Màu xanh dương này nhạt hơn màu kia.|This blue is lighter than that one.|“Lighter than” là so sánh hơn; “that one” thay cho màu kia.
Màu xanh dương kia đậm hơn.|That blue is darker.|“Darker” là so sánh hơn của “dark” khi nói sắc độ.
Màu đỏ này sáng hơn.|This red is brighter.|“Brighter” là so sánh hơn của “bright”, chỉ độ sáng.
Màu đỏ kia tối hơn.|That red is darker.|“Darker” chỉ sắc đỏ tối hơn; “that” chỉ màu ở xa hơn.
Hai màu này có giống nhau không?|Are these two colors the same?|“These two colors” là số nhiều nên câu hỏi với “be” dùng “are”.
Không, chúng khác nhau.|No, they are different.|“They” thay cho hai màu nên dùng “are”; “different” là khác nhau.
Màu hồng này nhạt hơn màu đỏ kia.|This pink is lighter than that red.|“Lighter than” so sánh hai sắc màu cụ thể; “this” và “that” phân biệt chúng.
Màu đen tối hơn màu xám.|Black is darker than grey.|“Darker than” so sánh sắc độ; tên màu có thể làm chủ ngữ.
Màu trắng sáng hơn màu kem.|White is brighter than cream.|“Brighter than” nói màu trắng sáng hơn màu kem.
Màu xanh lá này đậm hơn màu xanh lá kia.|This green is darker than that green.|“This” và “that” phân biệt hai sắc xanh; “darker than” là đậm hơn.
Bạn thích màu nào hơn?|Which color do you prefer?|“Which” hỏi chọn giữa các màu; “do” tạo câu hỏi với “you”.
Tôi thích màu nhạt hơn.|I prefer the lighter color.|“Lighter” đứng trước “color” để chỉ màu nhạt hơn.
Cái áo nào có màu tối hơn?|Which shirt is darker?|“Darker” là tính từ so sánh hơn sau “is”.
Áo của tôi tối màu hơn.|My shirt is darker.|“My shirt” là chủ ngữ số ít; “darker” nêu sắc độ tối hơn.
Chiếc cốc này và chiếc cốc kia cùng màu.|This cup and that cup are the same color.|Hai chủ ngữ nối bằng “and” nên dùng “are”.
Hai cây bút này khác màu.|These two pens are different colors.|“These two pens” số nhiều dùng “are”; “different colors” là khác màu.
Màu vàng này ấm hơn màu xanh dương.|This yellow looks warmer than blue.|“Looks warmer than” diễn tả cảm giác màu sắc; “this yellow” số ít dùng “looks”.
Màu xanh dương này trông mát hơn.|This blue looks cooler.|“Looks cooler” mô tả cảm giác thị giác, không phải nhiệt độ thật.
Tôi muốn chọn màu sáng hơn.|I want to choose a brighter color.|“Want to + động từ nguyên mẫu” nêu mong muốn; “brighter” là so sánh hơn.
Hãy đặt hai màu cạnh nhau.|Put the two colors next to each other.|“Next to each other” nghĩa là cạnh nhau để dễ so sánh.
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
