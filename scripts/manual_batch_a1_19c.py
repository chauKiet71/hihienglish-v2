import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-19-06": '''
Mẹ tôi đang ở trong bếp.|My mother is in the kitchen.|“In the kitchen” chỉ vị trí bên trong bếp.
Bố tôi đang ở phòng khách.|My father is in the living room.|“Is” đi với chủ ngữ số ít; “in” chỉ trong phòng.
Em trai tôi đang ở ngoài sân.|My younger brother is outside in the yard.|“Outside” là ngoài nhà; “in the yard” chỉ sân.
Chị tôi đang ở thư viện.|My sister is at the library.|“At the library” chỉ địa điểm của chị.
Bạn thân tôi đang ở đâu?|Where is my best friend?|“Where” hỏi vị trí của người được nhắc.
Bạn ấy đang ở trường.|My friend is at school.|“At school” nghĩa là ở trường.
Ông tôi ngồi trong vườn.|My grandfather is sitting in the garden.|“Is sitting” chỉ tư thế lúc này; “in the garden” chỉ nơi.
Bà tôi ở gần ông.|My grandmother is near him.|“Near him” nghĩa là ở gần ông; “him” thay cho ông.
Lan đang đứng trước cửa.|Lan is standing in front of the door.|“Is standing” chỉ hành động hiện tại; “in front of” là trước.
Bình đang đứng sau Lan.|Binh is standing behind Lan.|“Behind Lan” nghĩa là phía sau Lan.
Tôi đang ngồi bên trái cô giáo.|I'm sitting to the teacher's left.|“To ... left” chỉ vị trí bên trái; “teacher's” là sở hữu.
Minh ngồi bên phải tôi.|Minh is sitting to my right.|“To my right” chỉ vị trí bên phải tôi.
Các bạn đang ở trong lớp.|My friends are in the classroom.|“Friends” số nhiều nên dùng “are”; “in” là bên trong.
Giáo viên đang ở trước bảng.|The teacher is in front of the board.|“In front of” chỉ phía trước bảng.
Nhân viên bán hàng ở trong cửa hàng.|The shop assistant is inside the store.|“Inside” nhấn mạnh bên trong cửa hàng.
Khách hàng ở gần quầy thu ngân.|The customer is near the checkout counter.|“Near” nghĩa là gần; “checkout counter” là quầy thu ngân.
Mẹ đang chờ tôi ở cổng trường.|My mother is waiting for me at the school gate.|“Is waiting for” là đang chờ; “at” chỉ nơi.
Tôi đang đi đến chỗ mẹ.|I'm walking toward her.|“Toward her” chỉ hướng đi về phía mẹ.
Cả gia đình đang ở nhà tối nay.|The whole family is at home tonight.|“The whole family” dùng như số ít nên đi với “is”.
Không có ai ở ngoài đường lúc này.|No one is outside on the street now.|“No one” là không ai và đi với “is”.
''',
    "a1-19-07": '''
Hãy đi vào phòng khách.|Go into the living room.|“Into” chỉ chuyển động từ ngoài vào trong phòng.
Đi thẳng đến chiếc ghế sofa.|Go straight to the sofa.|“Go straight” là đi thẳng; “to the sofa” chỉ điểm đến.
Rẽ trái ở chiếc bàn nhỏ.|Turn left at the small table.|“Turn left” là rẽ trái; “at” chỉ mốc.
Chiếc đèn ở trên bàn.|The lamp is on the table.|“On” chỉ đèn nằm trên mặt bàn.
Hãy đứng trước chiếc đèn.|Stand in front of the lamp.|“In front of” chỉ vị trí phía trước đèn.
Đi đến cửa ở bên phải.|Go to the door on the right.|“On the right” xác định cánh cửa ở bên phải.
Qua cửa đó là nhà bếp.|The kitchen is through that door.|“Through that door” chỉ đi qua cửa sẽ tới bếp.
Tủ lạnh ở bên trái bạn.|The refrigerator is on your left.|“On your left” chỉ phía trái theo hướng người nghe.
Hãy đi đến tủ lạnh.|Walk to the refrigerator.|“Walk to” là đi bộ đến vật được nêu.
Cốc nước ở trên kệ bên cạnh.|The glass of water is on the nearby shelf.|“On the shelf” chỉ trên kệ; “nearby” là gần đó.
Hãy quay lại phòng khách.|Go back to the living room.|“Go back to” nghĩa là quay lại một nơi.
Đi qua chiếc bàn ăn.|Walk past the dining table.|“Past” chỉ đi ngang qua bàn.
Hành lang ở phía trước.|The hallway is straight ahead.|“Straight ahead” nghĩa là ngay phía trước.
Phòng ngủ của tôi ở cuối hành lang.|My bedroom is at the end of the hallway.|“At the end of” chỉ vị trí cuối hành lang.
Hãy vào phòng ngủ.|Go into the bedroom.|“Into” chỉ chuyển động vào trong phòng.
Chiếc bàn học ở bên phải cửa.|The desk is to the right of the door.|“To the right of” chỉ vị trí bên phải cửa.
Quyển sách ở trên bàn học.|The book is on the desk.|“On the desk” chỉ trên mặt bàn học.
Hãy đặt quyển sách vào cặp bên dưới bàn.|Put the book in the bag under the desk.|“In the bag” là trong cặp; “under the desk” tả vị trí cặp.
Bây giờ hãy đi ra cửa.|Now go to the door.|“Now” chỉ bước tiếp; “go to” là đi đến.
Bạn đã tìm được đường qua các phòng.|You've found your way through the rooms.|“Through the rooms” chỉ đường đi qua các phòng.
''',
    "a1-19-08": '''
Hãy xem bản đồ này.|Look at this map.|“Look at” là xem; “this” chỉ bản đồ ở gần.
Trường học nằm ở giữa bản đồ.|The school is in the middle of the map.|“In the middle of” chỉ vị trí ở giữa.
Thư viện ở bên trái trường.|The library is to the left of the school.|“To the left of” chỉ bên trái.
Công viên ở bên phải trường.|The park is to the right of the school.|“To the right of” chỉ bên phải.
Bưu điện ở phía trên công viên.|The post office is above the park on the map.|“Above” chỉ vị trí phía trên trên bản đồ.
Nhà tôi ở phía dưới thư viện.|My house is below the library on the map.|“Below” chỉ vị trí phía dưới trên bản đồ.
Siêu thị ở giữa nhà và trường.|The supermarket is between my house and the school.|“Between” chỉ ở giữa hai địa điểm.
Trạm xe buýt ở trước siêu thị.|The bus stop is in front of the supermarket.|“In front of” chỉ vị trí phía trước.
Hiệu thuốc ở sau bệnh viện.|The pharmacy is behind the hospital.|“Behind” chỉ phía sau.
Bệnh viện ở góc bên phải bản đồ.|The hospital is in the right corner of the map.|“In the right corner” chỉ góc bên phải.
Chợ ở gần công viên.|The market is near the park.|“Near” nghĩa là gần.
Tiệm bánh ở đối diện chợ.|The bakery is opposite the market.|“Opposite” nghĩa là đối diện.
Con đường chính chạy qua trường.|The main road runs past the school.|“Runs past” mô tả đường đi ngang qua trường.
Một con đường nhỏ nối nhà tôi với siêu thị.|A small road connects my house to the supermarket.|“Connects ... to” là nối hai địa điểm.
Mũi tên trên bản đồ chỉ hướng bắc.|The arrow on the map points north.|“Points north” nghĩa là chỉ hướng bắc.
Công viên nằm phía đông trường.|The park is east of the school.|“East of” chỉ phía đông so với trường.
Thư viện nằm phía tây trường.|The library is west of the school.|“West of” chỉ phía tây.
Tôi đánh dấu nhà mình bằng một chấm đỏ.|I mark my house with a red dot.|“Mark ... with” là đánh dấu bằng ký hiệu.
Tôi vẽ đường từ nhà đến thư viện.|I draw a line from my house to the library.|“From ... to ...” chỉ điểm đầu và điểm cuối.
Bây giờ tôi biết thư viện ở đâu.|Now I know where the library is.|Trong câu gián tiếp, “where the library is” giữ trật tự câu kể.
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
