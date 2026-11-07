import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-17-06": '''
Xin lỗi, nhà vệ sinh ở đâu ạ?|Excuse me, where is the restroom?|“Excuse me” mở lời lịch sự; “where” hỏi vị trí.
Nhà vệ sinh ở cuối hành lang.|The restroom is at the end of the hallway.|“At the end of” chỉ cuối hành lang.
Tôi có cần rẽ trái không?|Do I need to turn left?|“Need to” là cần làm; “turn left” là rẽ trái.
Không, cứ đi thẳng.|No, just go straight.|“Just” nghĩa là cứ; “go straight” là đi thẳng.
Nhà vệ sinh ở bên phải.|The restroom is on the right.|“On the right” chỉ vị trí bên phải.
Nó ở cạnh thang máy à?|Is it next to the elevator?|“Next to” nghĩa là ở cạnh; “it” thay cho nhà vệ sinh.
Đúng, nó ở cạnh thang máy.|Yes, it's next to the elevator.|“It's” là “it is”; “next to” chỉ vị trí.
Cảm ơn bạn đã chỉ đường.|Thank you for the directions.|“Thank you for” là cảm ơn vì điều gì; “directions” là lời chỉ đường.
Cho hỏi nhà vệ sinh trong thư viện ở đâu?|Where is the restroom in the library, please?|“In the library” giới hạn nơi tìm; “please” làm câu lịch sự.
Nó ở tầng hai.|It's on the second floor.|“On the second floor” chỉ vị trí tầng hai.
Tôi có thể đi cầu thang không?|Can I take the stairs?|“Can I” hỏi có thể làm gì; “take the stairs” là đi cầu thang.
Được, cầu thang ở phía kia.|Yes, the stairs are over there.|“Stairs” số nhiều đi với “are”; “over there” chỉ phía kia.
Nhà vệ sinh ở gần cầu thang.|The restroom is near the stairs.|“Near” nghĩa là gần; “stairs” là cầu thang.
Biển nhà vệ sinh màu xanh.|The restroom sign is blue.|“Restroom sign” là biển chỉ nhà vệ sinh; “is blue” nêu màu.
Xin lỗi, ở công viên có nhà vệ sinh không?|Excuse me, is there a restroom in the park?|“Is there” hỏi có một nơi hay không; “in the park” chỉ địa điểm.
Có, nó ở gần cổng phía bắc.|Yes, it's near the north gate.|“Near” chỉ ở gần; “north gate” là cổng phía bắc.
Từ đây đi bộ mất bao lâu?|How long does it take to walk there from here?|“How long” hỏi thời gian; “from here” là từ đây.
Khoảng hai phút.|About two minutes.|“About” nghĩa là khoảng; “two minutes” là hai phút.
Bạn sẽ thấy biển chỉ dẫn.|You'll see a sign.|“You'll” là “you will”; “a sign” là biển chỉ dẫn.
Cảm ơn, tôi tìm được rồi.|Thanks, I found it.|“Found” là quá khứ của “find”, nghĩa là đã tìm thấy.
''',
    "a1-17-07": '''
Công viên ở đâu?|Where is the park?|“Where” hỏi vị trí; “the park” chỉ công viên cụ thể.
Công viên ở gần nhà tôi.|The park is near my home.|“Near” nghĩa là gần.
Công viên nằm giữa thư viện và trường học.|The park is between the library and the school.|“Between” chỉ ở giữa hai nơi.
Thư viện ở bên trái công viên.|The library is to the left of the park.|“To the left of” chỉ vị trí bên trái.
Trường học ở bên phải công viên.|The school is to the right of the park.|“To the right of” chỉ vị trí bên phải.
Một con đường chạy dọc công viên.|A road runs along the park.|“Along” nghĩa là dọc theo; “runs” tả hướng con đường.
Cổng chính của công viên ở phía nam.|The park's main gate is on the south side.|“Park's” chỉ sở hữu; “south side” là phía nam.
Trạm xe buýt ở đối diện cổng.|The bus stop is opposite the gate.|“Opposite” nghĩa là ở đối diện.
Hiệu sách ở sau công viên.|The bookstore is behind the park.|“Behind” nghĩa là phía sau.
Tôi đi qua hiệu sách để đến công viên.|I pass the bookstore to get to the park.|“To get to” nêu mục đích; “pass” là đi ngang qua.
Công viên có ở cạnh chợ không?|Is the park next to the market?|Đảo “is” để hỏi vị trí; “next to” là cạnh.
Không, chợ ở xa hơn một chút.|No, the market is a little farther away.|“A little farther away” là xa hơn một chút.
Công viên cách đây một con phố.|The park is one block from here.|“One block from here” chỉ khoảng cách một dãy phố.
Hãy đi thẳng đến ngã tư.|Go straight to the intersection.|“Go straight” là đi thẳng; “intersection” là ngã tư.
Sau đó rẽ trái để đến công viên.|Then turn left to get to the park.|“Then” chỉ bước tiếp theo; “turn left” là rẽ trái.
Bạn sẽ thấy hàng cây ở cổng.|You'll see a row of trees at the gate.|“You'll see” nghĩa là sẽ thấy; “a row of” là một hàng.
Sân chơi nằm trong công viên.|The playground is inside the park.|“Inside the park” là bên trong công viên.
Hồ nhỏ ở phía đông công viên.|The small lake is on the east side of the park.|“East side” là phía đông; “of the park” xác định nơi.
Chúng tôi gặp nhau ở cổng công viên.|We meet at the park gate.|“At the park gate” chỉ địa điểm gặp.
Tôi rất dễ tìm thấy công viên.|I can find the park easily.|“Easily” bổ nghĩa cho “find”, nghĩa là dễ dàng.
''',
    "a1-17-08": '''
Chiều nay bạn muốn gặp ở đâu?|Where would you like to meet this afternoon?|“Where” hỏi nơi gặp; “would you like” là cách hỏi lịch sự.
Chúng ta gặp ở thư viện nhé.|Let's meet at the library.|“Let's” đề nghị cùng làm; “at the library” chỉ nơi.
Thư viện có ở gần nhà bạn không?|Is the library near your home?|Đảo “is” để hỏi; “near” nghĩa là gần.
Có, tôi đi bộ đến đó trong năm phút.|Yes, I can walk there in five minutes.|“In five minutes” chỉ thời gian cần để đến nơi.
Bạn muốn gặp ở cửa nào?|Which entrance should we meet at?|“Which entrance” hỏi lối vào cụ thể; “at” ở cuối câu tự nhiên.
Hãy gặp ở cửa chính.|Let's meet at the main entrance.|“Main entrance” là cửa chính; “at” chỉ vị trí gặp.
Thư viện đóng cửa lúc mấy giờ?|What time does the library close?|Sau “does” dùng động từ nguyên mẫu “close”.
Thư viện đóng cửa lúc năm giờ.|The library closes at five.|“Closes” đi với chủ ngữ số ít; “at five” chỉ giờ.
Vậy hãy gặp ở công viên sau đó.|Then let's meet at the park afterward.|“Afterward” là sau đó; “then” chuyển sang lựa chọn mới.
Công viên có nhiều ghế dài.|The park has many benches.|“Has” đi với “the park” số ít; “benches” là ghế dài.
Chúng ta ngồi gần hồ nhé.|Let's sit near the lake.|“Let's” là lời đề nghị; “near” là gần.
Nếu trời mưa thì sao?|What if it rains?|“What if” hỏi phương án trong một tình huống có thể xảy ra.
Nếu mưa, chúng ta gặp ở quán cà phê.|If it rains, let's meet at the café.|“If it rains” nêu điều kiện; “at” chỉ nơi gặp.
Quán cà phê ở đối diện công viên.|The café is opposite the park.|“Opposite” là ở đối diện.
Tôi biết quán đó.|I know that café.|“That café” chỉ quán vừa được nhắc.
Bạn có muốn gặp ở trạm xe buýt không?|Would you like to meet at the bus stop?|“Would you like to” hỏi ý muốn; “at the bus stop” là ở trạm xe buýt.
Không, ở đó khá ồn.|No, it's quite noisy there.|“Quite noisy” là khá ồn; “there” thay cho trạm.
Vậy chúng ta chọn thư viện.|Then let's choose the library.|“Then” nêu quyết định tiếp theo; “choose” là chọn.
Hẹn gặp bạn lúc bốn giờ ở cửa chính.|See you at four at the main entrance.|Hai cụm “at” lần lượt chỉ giờ và địa điểm.
Tôi sẽ đến đúng giờ.|I'll be there on time.|“On time” nghĩa là đúng giờ; “I'll” nói kế hoạch.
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
