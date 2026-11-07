import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-17-12": '''
Hãy đọc đoạn văn về đường đi học của Lan.|Read the passage about Lan's way to school.|“Lan's way to school” là đường Lan đi học; “passage” là đoạn văn.
Lan sống gần trường.|Lan lives near the school.|“Lives” đi với Lan số ít; “near” nghĩa là gần.
Lan đi học bằng cách nào?|How does Lan get to school?|“How” hỏi cách đi; sau “does” dùng “get”.
Lan đi bộ đến trường.|Lan walks to school.|“Walks” đi với chủ ngữ số ít; “to school” chỉ đích đến.
Đầu tiên Lan đi qua một công viên.|First, Lan passes a park.|“First” chỉ bước đầu; “passes” là đi ngang qua.
Công viên có ở gần nhà Lan không?|Is the park near Lan's home?|Đảo “is” để hỏi; “near” chỉ khoảng cách gần.
Có, công viên ở đối diện nhà Lan.|Yes, the park is opposite Lan's home.|“Opposite” nghĩa là ở đối diện.
Sau công viên, Lan rẽ phải.|After the park, Lan turns right.|“After the park” chỉ mốc; “turns right” là rẽ phải.
Lan đi qua địa điểm nào tiếp theo?|Which place does Lan pass next?|“Which place” hỏi địa điểm; sau “does” dùng “pass”.
Lan đi qua thư viện.|Lan passes the library.|“Passes” đi với chủ ngữ số ít; “the library” là thư viện đã nhắc.
Thư viện nằm cạnh trường.|The library is next to the school.|“Next to” chỉ hai nơi ở cạnh nhau.
Hãy chọn hình chỉ đúng đường của Lan.|Choose the picture showing Lan's route.|“Showing Lan's route” bổ nghĩa cho hình có đường đi của Lan.
Hãy đọc đoạn văn về khu phố của Bình.|Read the passage about Binh's neighborhood.|“Neighborhood” là khu phố; “about” nêu chủ đề.
Nhà Bình ở gần siêu thị.|Binh's house is near the supermarket.|“Binh's” chỉ nhà của Bình; “near” là gần.
Tiệm bánh ở đâu?|Where is the bakery?|“Where” hỏi vị trí tiệm bánh.
Tiệm bánh ở giữa siêu thị và bưu điện.|The bakery is between the supermarket and the post office.|“Between” chỉ ở giữa hai địa điểm.
Bình mua bánh mì ở đâu?|Where does Binh buy bread?|Sau “does” dùng động từ nguyên mẫu “buy”.
Bình mua bánh mì ở tiệm bánh.|Binh buys bread at the bakery.|“Buys” đi với chủ ngữ số ít; “at” chỉ nơi mua.
Công viên có gần nhà Bình không?|Is the park near Binh's house?|Đảo “is” lên trước chủ ngữ để hỏi vị trí.
Không, công viên ở xa hơn thư viện.|No, the park is farther away than the library.|“Farther away than” so khoảng cách của hai nơi.
''',
    "a1-17-13": '''
Bạn thấy biển nào ở phía trước?|Which sign do you see ahead?|“Which sign” hỏi chọn biển; “ahead” là phía trước.
Tôi thấy biển “Thư viện”.|I see a “Library” sign.|“A ... sign” chỉ một biển; “Library” là thư viện.
Mũi tên chỉ hướng nào?|Which way does the arrow point?|“Which way” hỏi hướng; “point” là chỉ.
Mũi tên chỉ sang trái.|The arrow points left.|“Points” đi với chủ ngữ số ít; “left” là trái.
Vậy hãy rẽ trái ở góc phố.|Then turn left at the corner.|“Then” nối bước tiếp theo; “at the corner” chỉ nơi rẽ.
Tôi cũng thấy biển “Nhà vệ sinh”.|I also see a “Restroom” sign.|“Also” bổ sung điều nhìn thấy; “Restroom” là nhà vệ sinh.
Nhà vệ sinh ở đâu?|Where is the restroom?|“Where” hỏi vị trí của nhà vệ sinh.
Biển chỉ nó ở bên phải.|The sign says it's on the right.|“Says” diễn tả thông tin biển chỉ; “on the right” là bên phải.
Nó ở trước hay sau thang máy?|Is it before or after the elevator?|“Before or after” hỏi thứ tự vị trí dọc đường đi.
Nó ở sau thang máy.|It's after the elevator.|“After” chỉ vị trí phía sau mốc thang máy trên đường đi.
Bạn có thấy biển “Lối vào” không?|Do you see the “Entrance” sign?|“Do you see” hỏi có nhìn thấy; “Entrance” là lối vào.
Có, biển ở trên cánh cửa.|Yes, it's above the door.|“Above” chỉ vị trí cao hơn cánh cửa.
Chúng ta đi vào bằng cửa đó.|We go in through that door.|“Through that door” là đi qua cánh cửa đó.
Biển “Lối ra” ở đâu?|Where is the “Exit” sign?|“Exit” là lối ra; “where” hỏi vị trí.
Nó ở cạnh cầu thang.|It's next to the stairs.|“Next to” chỉ ở cạnh; “stairs” là cầu thang.
Xin lỗi, nhà vệ sinh ở tầng này không?|Excuse me, is the restroom on this floor?|“Excuse me” mở lời lịch sự; “on this floor” là ở tầng này.
Không, nó ở tầng trên.|No, it's upstairs.|“Upstairs” nghĩa là ở tầng trên.
Tôi đi cầu thang được không?|Can I take the stairs?|“Can I” hỏi có thể làm gì; “take the stairs” là đi cầu thang.
Được, hãy đi theo biển màu xanh.|Yes, follow the blue sign.|“Follow” là đi theo chỉ dẫn; “blue” chỉ màu biển.
Cảm ơn, tôi thấy biển rồi.|Thanks, I can see the sign now.|“Can see” là nhìn thấy; “now” là lúc này.
''',
    "a1-17-14": '''
Hãy viết công viên ở đâu.|Write where the park is.|“Where the park is” là mệnh đề chỉ vị trí.
Công viên ở gần trường tôi.|The park is near my school.|“Near” nghĩa là gần.
Nó nằm giữa thư viện và siêu thị.|It's between the library and the supermarket.|“Between” chỉ ở giữa hai nơi.
Trạm xe buýt ở đối diện cổng công viên.|The bus stop is opposite the park gate.|“Opposite” nghĩa là đối diện.
Hãy viết đường đi từ trường đến công viên.|Write the way from school to the park.|“From ... to ...” chỉ điểm đầu và điểm đến.
Đi thẳng một con phố.|Go straight for one block.|“Go straight” là đi thẳng; “one block” là một dãy phố.
Sau đó rẽ trái ở hiệu sách.|Then turn left at the bookstore.|“Then” chỉ bước kế tiếp; “at” chỉ mốc rẽ.
Công viên ở bên phải.|The park is on the right.|“On the right” chỉ vị trí bên phải.
Hãy chọn nơi gặp bạn chiều nay.|Choose a place to meet your friend this afternoon.|“To meet” nêu mục đích chọn nơi.
Chúng ta gặp ở cổng công viên nhé.|Let's meet at the park gate.|“Let's” là lời đề nghị; “at” chỉ điểm gặp.
Bạn có thể đến lúc bốn giờ không?|Can you come at four?|“Can you” hỏi khả năng; “at four” chỉ giờ.
Được, tôi sẽ đến đúng giờ.|Yes, I'll be there on time.|“On time” là đúng giờ; “I'll” nói dự định.
Nếu trời mưa thì sao?|What if it rains?|“What if” hỏi phương án khi một điều có thể xảy ra.
Chúng ta gặp ở thư viện gần đó.|We can meet at the nearby library.|“Nearby” nghĩa là ở gần; “at” chỉ nơi gặp.
Ở đó chúng ta không bị ướt.|We won't get wet there.|“Won't get wet” nghĩa là sẽ không bị ướt; “there” chỉ thư viện.
Hãy viết địa điểm dự phòng vào tin nhắn.|Write the backup place in the message.|“Backup place” là địa điểm dự phòng; “in the message” là trong tin nhắn.
Tôi sẽ nhắn: “Gặp ở thư viện nếu mưa.”|I'll text, “Meet at the library if it rains.”|“If it rains” nêu điều kiện; “text” là nhắn tin.
Bạn tôi biết đường đến thư viện.|My friend knows the way to the library.|“Knows” đi với chủ ngữ số ít; “the way to” là đường đến.
Chúng tôi sẽ gặp ở một trong hai nơi.|We'll meet at one of the two places.|“One of the” đi với danh từ số nhiều “places”.
Tôi mong được gặp bạn chiều nay.|I'm looking forward to seeing you this afternoon.|Sau “look forward to” dùng dạng “-ing”: “seeing”.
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
