import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-19-12": '''
Hãy đọc đoạn văn về lớp học.|Read the passage about the classroom.|“Passage” là đoạn văn; “about” nêu chủ đề.
Lan ngồi trước Bình.|Lan sits in front of Binh.|“In front of” chỉ vị trí phía trước.
Bình ngồi ở đâu?|Where does Binh sit?|“Where” hỏi vị trí; sau “does” dùng “sit”.
Bình ngồi sau Lan.|Binh sits behind Lan.|“Behind” nghĩa là phía sau.
Minh ngồi bên trái Lan.|Minh sits to Lan's left.|“Lan's left” là phía trái của Lan; “to” chỉ vị trí.
Hoa ngồi bên phải Lan.|Hoa sits to Lan's right.|“Lan's right” là phía phải của Lan.
Hãy chọn học sinh ở bên trái Lan.|Choose the student to Lan's left.|“To Lan's left” xác định học sinh cần chọn.
Đó là Minh.|It's Minh.|“It's” dùng để xác định người được hỏi.
Hãy đọc câu về phòng khách.|Read the sentence about the living room.|“About the living room” nêu chủ đề câu.
Câu ghi: “Ghế sofa ở trước ti vi.”|The sentence says, “The sofa is in front of the television.”|“Says” dẫn nội dung câu; “in front of” là trước.
Ti vi có ở sau ghế sofa không?|Is the television behind the sofa?|Đảo “is” để hỏi; “behind” là phía sau.
Có, ti vi ở sau ghế sofa.|Yes, the television is behind the sofa.|“Behind the sofa” nêu vị trí tương đối.
Chiếc đèn ở bên trái ghế sofa.|The lamp is to the left of the sofa.|“To the left of” chỉ bên trái.
Kệ sách ở bên phải ghế sofa.|The bookshelf is to the right of the sofa.|“To the right of” chỉ bên phải.
Hãy chọn hình có đèn bên trái.|Choose the picture with the lamp on the left.|“On the left” chỉ vị trí trong hình.
Hãy đọc đoạn về sân trường.|Read the passage about the schoolyard.|“Schoolyard” là sân trường; “about” nêu chủ đề.
Cổng ở trước sân chơi.|The gate is in front of the playground.|“In front of” chỉ cổng ở phía trước sân chơi.
Thư viện ở sau sân chơi.|The library is behind the playground.|“Behind” chỉ thư viện ở phía sau.
Cầu thang ở bên phải thư viện.|The stairs are to the right of the library.|“Stairs” số nhiều đi với “are”; “to the right of” là bên phải.
Hãy viết nơi ở bên phải thư viện.|Write down what is to the right of the library.|“What is to the right of” hỏi vật hoặc nơi ở bên phải.
''',
    "a1-19-13": '''
Chìa khóa của bạn ở đâu?|Where are your keys?|“Keys” số nhiều nên câu hỏi dùng “are”.
Chúng ở trên bàn bếp.|They're on the kitchen table.|“They're” thay cho chìa khóa; “on” chỉ trên mặt bàn.
Bạn có thấy chiếc cặp của tôi không?|Can you see my schoolbag?|“Can you see” hỏi người nghe có thấy vật không.
Nó ở dưới ghế.|It's under the chair.|“Under” là phía dưới; “it” thay cho cặp.
Quyển sách của Lan ở đâu?|Where is Lan's book?|“Lan's” chỉ sở hữu; “where” hỏi vị trí.
Nó ở trong ngăn kéo.|It's in the drawer.|“In the drawer” chỉ bên trong ngăn kéo.
Mẹ bạn đang ở đâu?|Where is your mother?|“Where” hỏi vị trí của một người.
Mẹ tôi đang ở trong bếp.|My mother is in the kitchen.|“In the kitchen” chỉ bên trong bếp.
Bố bạn có ở nhà không?|Is your father at home?|Đảo “is” để hỏi; “at home” là ở nhà.
Không, bố tôi đang ở chỗ làm.|No, he's at work.|“At work” nghĩa là ở nơi làm việc; “he's” thay cho bố.
Em trai bạn đang ở đâu?|Where is your younger brother?|“Where” hỏi nơi hiện tại của em trai.
Em ấy đang chơi ngoài sân.|He's playing outside in the yard.|“Is playing” chỉ hành động đang diễn ra; “outside” là ngoài nhà.
Con mèo của bạn ở đâu?|Where is your cat?|“Where” hỏi vị trí của con mèo.
Nó đang ngủ dưới giường.|It's sleeping under the bed.|“Is sleeping” chỉ lúc này; “under” là dưới.
Bạn thân của bạn đang ở thư viện à?|Is your best friend at the library?|Đảo “is” để hỏi vị trí; “at” chỉ địa điểm.
Đúng, bạn ấy đang đọc sách ở đó.|Yes, my friend is reading there.|“Is reading” chỉ hành động hiện tại; “there” thay cho thư viện.
Còn bạn đang ở đâu?|And where are you?|“Where are you” hỏi vị trí của người đối thoại.
Tôi đang ở phòng khách.|I'm in the living room.|“I'm” là “I am”; “in” chỉ bên trong phòng.
Điện thoại của bạn ở cạnh bạn không?|Is your phone next to you?|“Next to you” hỏi vật có ở sát bên người nghe không.
Có, nó ở ngay bên tay phải tôi.|Yes, it's next to my right hand.|“Next to” nghĩa là ở cạnh; “right hand” là tay phải.
''',
    "a1-19-14": '''
Hãy viết đường đi từ cửa đến bàn học.|Write the way from the door to the desk.|“From ... to ...” chỉ điểm đầu và điểm đến.
Đi thẳng vào phòng.|Go straight into the room.|“Into” chỉ chuyển động vào trong phòng.
Rẽ trái ở chiếc ghế.|Turn left at the chair.|“Turn left” là rẽ trái; “at” chỉ mốc.
Chiếc bàn học ở bên phải bạn.|The desk is on your right.|“On your right” chỉ phía phải theo hướng người đi.
Quyển sách ở trên bàn học.|The book is on the desk.|“On” chỉ vật trên bề mặt bàn.
Hãy viết đường từ bàn học đến kệ sách.|Write the way from the desk to the bookshelf.|“From ... to ...” nối hai đồ vật làm mốc.
Đi qua chiếc giường.|Walk past the bed.|“Past” nghĩa là đi ngang qua.
Kệ sách ở sau giường.|The bookshelf is behind the bed.|“Behind” chỉ vị trí phía sau.
Hãy xem bản đồ khu phố.|Look at the neighborhood map.|“Look at” là xem; “neighborhood map” là bản đồ khu phố.
Công viên nằm bên trái trường.|The park is to the left of the school.|“To the left of” chỉ vị trí bên trái.
Thư viện nằm bên phải trường.|The library is to the right of the school.|“To the right of” chỉ vị trí bên phải.
Nhà tôi ở trước công viên.|My house is in front of the park.|“In front of” chỉ phía trước công viên.
Siêu thị ở sau thư viện.|The supermarket is behind the library.|“Behind” nghĩa là phía sau.
Hãy đánh dấu trạm xe buýt trên bản đồ.|Mark the bus stop on the map.|“Mark ... on” là đánh dấu lên bản đồ.
Trạm xe buýt ở giữa công viên và thư viện.|The bus stop is between the park and the library.|“Between” chỉ ở giữa hai nơi.
Hãy vẽ đường từ nhà tôi đến trạm.|Draw a line from my house to the stop.|“Draw a line” là vẽ đường; “to the stop” chỉ điểm đến.
Đầu tiên hãy đi thẳng đến công viên.|First, go straight to the park.|“First” chỉ bước đầu; “go straight” là đi thẳng.
Sau đó rẽ phải ở cổng công viên.|Then turn right at the park gate.|“Then” chỉ bước tiếp; “turn right” là rẽ phải.
Trạm xe buýt sẽ ở bên trái.|The bus stop will be on the left.|“Will be” chỉ vị trí sẽ gặp khi đi tiếp; “on the left” là bên trái.
Tôi đã vẽ xong đường đi trên bản đồ.|I've finished drawing the route on the map.|“Finished drawing” nghĩa là đã vẽ xong; “route” là đường đi.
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
