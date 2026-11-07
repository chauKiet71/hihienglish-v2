import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-11-12": '''
Hãy đọc đoạn văn về phòng khách.|Read the passage about the living room.|“Passage” là đoạn văn; “about” nêu chủ đề.
Đoạn văn ghi: “Ghế sofa ở cạnh cửa sổ.”|The passage says, “The sofa is next to the window.”|“Says” dẫn thông tin trong văn bản; “next to” là cạnh.
Ghế sofa ở đâu?|Where is the sofa?|“Where” hỏi vị trí của ghế sofa.
Ghế sofa ở cạnh cửa sổ.|The sofa is next to the window.|“Next to” chỉ vị trí bên cạnh.
Hãy tìm chiếc đèn trong đoạn văn.|Find the lamp in the passage.|“Find” là tìm; “in the passage” chỉ nơi đọc thông tin.
Chiếc đèn ở trên bàn.|The lamp is on the table.|“On” chỉ đèn nằm trên mặt bàn.
Đồ vật nào ở trên bàn?|Which object is on the table?|“Which object” hỏi chọn đồ vật; “on” chỉ trên bàn.
Đó là chiếc đèn.|It's the lamp.|“It's” là “it is”; “the lamp” chỉ vật đã xác định.
Hãy đọc nhãn trên hình.|Read the label on the picture.|“Label” là nhãn; “on the picture” chỉ trên hình.
Nhãn ghi: “Kệ sách ở sau ghế.”|The label says, “The bookshelf is behind the chair.”|“Behind” chỉ vị trí phía sau ghế.
Kệ sách ở đâu?|Where is the bookshelf?|“Where” hỏi nơi đặt kệ sách.
Kệ sách ở sau ghế.|The bookshelf is behind the chair.|“Behind” nghĩa là phía sau.
Hãy chọn hình có chiếc giường.|Choose the picture with the bed.|“With the bed” chỉ hình có giường.
Chiếc giường ở giữa phòng.|The bed is in the middle of the room.|“In the middle of” chỉ ở giữa phòng.
Chiếc tủ ở bên trái giường.|The wardrobe is to the left of the bed.|“To the left of” chỉ vị trí bên trái.
Chiếc gương ở bên phải giường.|The mirror is to the right of the bed.|“To the right of” chỉ vị trí bên phải.
Hãy đọc câu về nhà bếp.|Read the sentence about the kitchen.|“About the kitchen” nêu chủ đề của câu.
Câu ghi: “Tủ lạnh ở cạnh cửa.”|The sentence says, “The refrigerator is next to the door.”|“The sentence says” dẫn nội dung câu được đọc.
Tủ lạnh có ở cạnh cửa không?|Is the refrigerator next to the door?|Đảo “is” lên đầu để hỏi vị trí.
Có, tủ lạnh ở cạnh cửa.|Yes, the refrigerator is next to the door.|“Yes” xác nhận; “next to” nêu lại vị trí.
''',
    "a1-11-13": '''
Phòng ngủ của bạn như thế nào?|What is your bedroom like?|“What ... like?” hỏi đặc điểm của căn phòng.
Phòng ngủ của tôi nhỏ nhưng ấm cúng.|My bedroom is small but cozy.|“But” nối hai đặc điểm; “cozy” là ấm cúng.
Trong phòng có giường không?|Is there a bed in your room?|“Is there” hỏi có một đồ vật hay không.
Có, giường ở cạnh cửa sổ.|Yes, the bed is next to the window.|“Next to” chỉ giường ở bên cạnh cửa sổ.
Bạn có bàn học không?|Do you have a desk?|“Do you have” hỏi sở hữu; “a desk” là bàn học.
Có, bàn học ở trước giường.|Yes, my desk is in front of the bed.|“In front of” chỉ phía trước giường.
Phòng bạn có bao nhiêu cửa sổ?|How many windows are in your room?|“How many” hỏi số lượng cửa sổ đếm được.
Phòng tôi có hai cửa sổ.|My room has two windows.|“Has” đi với “my room” số ít; “windows” số nhiều.
Bạn để sách ở đâu?|Where do you keep your books?|“Where” hỏi vị trí; “keep” là cất giữ.
Tôi để sách trên kệ.|I keep my books on a shelf.|“On a shelf” chỉ trên một chiếc kệ.
Nhà bạn có bao nhiêu phòng?|How many rooms does your house have?|Sau “does”, động từ chính giữ dạng “have”.
Nhà tôi có năm phòng.|My house has five rooms.|“Five rooms” là số nhiều; “has” đi với “house”.
Có bao nhiêu phòng ngủ?|How many bedrooms are there?|“There” dùng trong cấu trúc hỏi số lượng phòng hiện có.
Có hai phòng ngủ.|There are two bedrooms.|“There are” đi với danh từ số nhiều.
Nhà bạn có mấy phòng tắm?|How many bathrooms does your house have?|“How many” hỏi số lượng phòng tắm.
Nhà tôi chỉ có một phòng tắm.|My house has only one bathroom.|“Only” nhấn mạnh chỉ có một phòng.
Phòng khách ở đâu?|Where is the living room?|“Where” hỏi vị trí của phòng khách.
Phòng khách ở cạnh nhà bếp.|The living room is next to the kitchen.|“Next to” chỉ hai phòng kề nhau.
Bạn thích phòng nào nhất?|Which room do you like best?|“Which room” hỏi chọn một phòng; “best” là thích nhất.
Tôi thích phòng ngủ vì ở đó yên tĩnh.|I like my bedroom because it's quiet.|“Because” nêu lý do; “quiet” nghĩa là yên tĩnh.
''',
    "a1-11-14": '''
Hãy viết một câu về căn bếp.|Write a sentence about the kitchen.|“Write a sentence” là viết một câu; “about” nêu chủ đề.
Căn bếp của tôi nhỏ.|My kitchen is small.|“My” chỉ sở hữu; “small” mô tả kích thước.
Trong bếp có một chiếc bàn.|There is a table in the kitchen.|“There is” giới thiệu một vật; “in” chỉ bên trong.
Tủ lạnh ở bên trái bàn.|The refrigerator is to the left of the table.|“To the left of” chỉ vị trí bên trái.
Trên bàn có một bát trái cây.|There is a bowl of fruit on the table.|“A bowl of” chỉ một bát; “on” chỉ trên bàn.
Tôi giúp mẹ nấu ăn trong bếp.|I help my mother cook in the kitchen.|Sau “help” có thể dùng động từ nguyên mẫu “cook”.
Hãy viết về phòng khách.|Write about the living room.|“About” giới thiệu chủ đề đoạn viết.
Phòng khách của tôi sáng.|My living room is bright.|“Bright” là sáng; “is” nối phòng với đặc điểm.
Có hai cửa sổ lớn.|There are two large windows.|“There are” đi với “two windows” số nhiều.
Ghế sofa ở giữa phòng.|The sofa is in the middle of the room.|“In the middle of” nghĩa là ở giữa phòng.
Ti vi ở phía đối diện ghế sofa.|The television is opposite the sofa.|“Opposite” nghĩa là ở phía đối diện.
Chúng tôi xem phim trong phòng khách.|We watch movies in the living room.|“Watch movies” là xem phim; “in” chỉ nơi.
Căn bếp ở cạnh phòng khách.|The kitchen is next to the living room.|“Next to” chỉ hai phòng nằm cạnh nhau.
Có một cánh cửa giữa hai phòng.|There is a door between the two rooms.|“Between” dùng khi cánh cửa ở giữa hai phòng.
Em tôi chạy từ phòng khách vào bếp.|My younger sibling runs from the living room into the kitchen.|“From ... into” chỉ hướng di chuyển từ phòng này vào phòng kia.
Mẹ tôi đang ở trong bếp.|My mother is in the kitchen.|“In the kitchen” chỉ vị trí hiện tại của mẹ.
Bố tôi đang ngồi trên ghế sofa.|My father is sitting on the sofa.|“Is sitting” chỉ hành động đang diễn ra; “on” chỉ vị trí ngồi.
Phòng khách có một tấm thảm mềm.|The living room has a soft rug.|“Has” diễn tả căn phòng có đồ vật; “soft” tả thảm.
Căn bếp có mùi thức ăn thơm.|The kitchen smells of delicious food.|“Smells of” diễn tả mùi thức ăn tỏa ra từ căn bếp.
Tôi thích cả hai căn phòng.|I like both rooms.|“Both” chỉ hai căn phòng vừa mô tả.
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
