import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-19-03": '''
Chiếc ghế ở trước bàn.|The chair is in front of the table.|“In front of” chỉ vị trí phía trước.
Chiếc bàn ở sau ghế.|The table is behind the chair.|“Behind” nghĩa là ở phía sau.
Con mèo đứng trước cửa.|The cat is standing in front of the door.|“Is standing” chỉ tư thế hiện tại; “in front of” là trước.
Con chó ở sau cánh cửa.|The dog is behind the door.|“Behind the door” chỉ vị trí phía sau cửa.
Công viên ở trước trường học.|The park is in front of the school.|“In front of the school” là phía trước trường.
Nhà để xe ở sau nhà.|The garage is behind the house.|“Behind the house” chỉ phía sau nhà.
Ai đang đứng trước bạn?|Who is standing in front of you?|“Who” hỏi người; “in front of you” là trước bạn.
Lan đang đứng trước tôi.|Lan is standing in front of me.|“Is standing” chỉ vị trí lúc này; “me” là tôi ở vị trí tân ngữ.
Ai đang đứng sau bạn?|Who is standing behind you?|“Behind you” hỏi người ở phía sau.
Bình đang đứng sau tôi.|Binh is standing behind me.|“Behind me” nghĩa là phía sau tôi.
Tôi xếp hàng sau chị gái.|I stand in line behind my sister.|“Stand in line” là xếp hàng; “behind” chỉ thứ tự vị trí.
Một bạn nhỏ đứng trước chị ấy.|A little child stands in front of her.|“In front of her” nghĩa là phía trước chị ấy.
Xe đạp ở trước nhà.|The bicycle is in front of the house.|“In front of” chỉ xe đạp phía trước nhà.
Chiếc ô tô ở sau xe đạp.|The car is behind the bicycle.|“Behind” chỉ ô tô phía sau xe đạp.
Cửa hàng ở sau bưu điện.|The store is behind the post office.|“Behind the post office” xác định vị trí cửa hàng.
Trạm xe buýt ở trước bưu điện.|The bus stop is in front of the post office.|“In front of” chỉ trạm ở phía trước.
Hãy đặt hộp trước chiếc gương.|Put the box in front of the mirror.|“Put ... in front of” là đặt vật ở phía trước.
Đừng giấu sách sau chiếc gương.|Don't hide the book behind the mirror.|“Behind the mirror” chỉ nơi giấu ở phía sau.
Tôi ngồi ở phía trước lớp.|I sit at the front of the classroom.|“At the front of” chỉ vị trí ở đầu lớp.
Bạn tôi ngồi ở phía sau lớp.|My friend sits at the back of the classroom.|“At the back of” chỉ vị trí ở cuối lớp.
''',
    "a1-19-04": '''
Chiếc cốc ở bên trái đĩa.|The cup is to the left of the plate.|“To the left of” chỉ vị trí bên trái của vật khác.
Chiếc thìa ở bên phải đĩa.|The spoon is to the right of the plate.|“To the right of” chỉ vị trí bên phải.
Bạn ngồi bên trái tôi.|You sit to my left.|“To my left” nghĩa là ở bên trái tôi.
Lan ngồi bên phải tôi.|Lan sits to my right.|“To my right” chỉ phía bên phải tôi.
Cửa sổ ở bên trái cửa ra vào.|The window is to the left of the door.|“To the left of” chỉ cửa sổ phía trái cửa.
Chiếc gương ở bên phải cửa.|The mirror is to the right of the door.|“To the right of” chỉ gương phía phải cửa.
Hiệu sách ở bên trái đường.|The bookstore is on the left side of the street.|“On the left side of” chỉ bên trái con đường.
Tiệm bánh ở bên phải đường.|The bakery is on the right side of the street.|“On the right side of” chỉ bên phải con đường.
Hãy rẽ trái ở ngã tư.|Turn left at the intersection.|“Turn left” là rẽ trái; “at” chỉ mốc rẽ.
Sau đó rẽ phải ở ngân hàng.|Then turn right at the bank.|“Then” chỉ bước tiếp; “turn right” là rẽ phải.
Công viên ở bên phải bạn.|The park is on your right.|“On your right” chỉ phía phải theo hướng người nghe.
Thư viện ở bên trái bạn.|The library is on your left.|“On your left” chỉ phía trái theo hướng người nghe.
Tay trái của tôi cầm sách.|My left hand holds a book.|“Left hand” là tay trái; “holds” đi với chủ ngữ số ít.
Tay phải của tôi cầm bút.|My right hand holds a pen.|“Right hand” là tay phải; “a pen” là một chiếc bút.
Trong hình, con mèo ở bên trái.|In the picture, the cat is on the left.|“On the left” chỉ vị trí trong hình.
Con chó ở bên phải con mèo.|The dog is to the right of the cat.|“To the right of” so vị trí hai con vật.
Chiếc bàn học ở góc trái phòng.|The desk is in the left corner of the room.|“In the left corner” là ở góc bên trái.
Kệ sách ở góc phải phòng.|The bookshelf is in the right corner of the room.|“In the right corner” là ở góc bên phải.
Hãy đặt chiếc đèn bên trái máy tính.|Put the lamp to the left of the computer.|“Put ... to the left of” là đặt ở bên trái.
Hãy đặt quyển vở bên phải máy tính.|Put the notebook to the right of the computer.|“To the right of” chỉ vị trí cần đặt.
''',
    "a1-19-05": '''
Chìa khóa của tôi ở đâu?|Where are my keys?|“Where” hỏi vị trí; “keys” số nhiều nên dùng “are”.
Chúng ở trên bàn.|They're on the table.|“They're” thay cho chìa khóa; “on” chỉ trên mặt bàn.
Chiếc cặp của bạn ở đâu?|Where is your schoolbag?|“Where is” hỏi vật số ít; “your” chỉ sở hữu.
Nó ở dưới ghế.|It's under the chair.|“Under” nghĩa là phía dưới; “it” thay cho cặp.
Quyển sách ở đâu?|Where is the book?|“Where” hỏi nơi đặt sách; “the book” chỉ cuốn cụ thể.
Nó ở trong ngăn kéo.|It's in the drawer.|“In” chỉ bên trong; “drawer” là ngăn kéo.
Mũ của tôi ở đâu?|Where is my hat?|“My hat” là mũ của tôi; “where” hỏi vị trí.
Nó ở trên kệ cạnh cửa.|It's on the shelf near the door.|“On the shelf” chỉ trên kệ; “near” là gần.
Bạn có thấy điện thoại của tôi không?|Can you see my phone?|“Can you see” hỏi người nghe có nhìn thấy không.
Tôi thấy nó ở sau chiếc gối.|I see it behind the pillow.|“Behind” chỉ phía sau; “it” thay cho điện thoại.
Đôi giày của em ở đâu?|Where are your shoes?|“Shoes” số nhiều nên dùng “are”.
Chúng ở ngoài cửa.|They're outside the door.|“Outside” nghĩa là ở phía ngoài.
Cái ô ở đâu?|Where is the umbrella?|“The umbrella” là chiếc ô cụ thể; “where” hỏi nơi.
Nó ở cạnh tủ lạnh.|It's next to the refrigerator.|“Next to” nghĩa là ở cạnh.
Đồ chơi của em trai tôi ở đâu?|Where are my younger brother's toys?|“Toys” số nhiều đi với “are”; “brother's” chỉ sở hữu.
Chúng ở trong hộp màu xanh.|They're in the blue box.|“In the blue box” chỉ bên trong hộp màu xanh.
Con mèo ở đâu?|Where is the cat?|“Where” hỏi vị trí của con mèo.
Nó đang ở dưới gầm giường.|It's under the bed.|“Under the bed” chỉ dưới gầm giường.
Hãy hỏi trước khi lấy đồ của người khác.|Ask before taking someone else's things.|“Before taking” là trước khi lấy; “someone else's” chỉ đồ của người khác.
Bây giờ tôi đã tìm thấy mọi thứ.|I've found everything now.|“I've found” nói đã tìm thấy; “everything” là mọi thứ.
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
