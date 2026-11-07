import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-11-03": '''
Đây là một chiếc bàn.|This is a table.|“This is” giới thiệu đồ vật ở gần; “a” đứng trước danh từ số ít.
Chiếc bàn ở trong phòng ăn.|The table is in the dining room.|“The table” chỉ bàn đã nhắc; “in” chỉ vị trí bên trong.
Đây là một chiếc ghế.|This is a chair.|“A chair” là một chiếc ghế đếm được.
Có bốn chiếc ghế quanh bàn.|There are four chairs around the table.|“There are” đi với danh từ số nhiều; “around” là xung quanh.
Đó là một chiếc ghế sofa.|That is a sofa.|“That” chỉ đồ vật ở xa; “a sofa” là một chiếc ghế sofa.
Ghế sofa ở trong phòng khách.|The sofa is in the living room.|“In the living room” chỉ vị trí của ghế sofa.
Đây là một chiếc giường.|This is a bed.|“A bed” là một chiếc giường; “this” chỉ vật ở gần.
Tôi ngủ trên giường.|I sleep in my bed.|Tiếng Anh thường dùng “in bed” khi nói nằm ngủ trên giường.
Đây là một chiếc tủ quần áo.|This is a wardrobe.|“Wardrobe” là tủ đựng quần áo.
Quần áo của tôi ở trong tủ.|My clothes are in the wardrobe.|“Clothes” số nhiều đi với “are”; “in” chỉ bên trong.
Đây là một chiếc đèn.|This is a lamp.|“A lamp” là một chiếc đèn để bàn hoặc đèn đứng.
Chiếc đèn ở cạnh giường.|The lamp is next to the bed.|“Next to” nghĩa là ở bên cạnh.
Đó là một cái kệ sách.|That is a bookshelf.|“Bookshelf” là kệ sách; “that” chỉ vật ở xa.
Sách ở trên kệ.|The books are on the shelf.|“Books” số nhiều đi với “are”; “on” chỉ trên bề mặt.
Đây là một chiếc gương.|This is a mirror.|“Mirror” là gương; “a” chỉ một chiếc.
Chiếc gương ở trong phòng tắm.|The mirror is in the bathroom.|“In the bathroom” chỉ vị trí của gương.
Đó là một chiếc tủ lạnh.|That is a refrigerator.|“Refrigerator” là tủ lạnh; “that” chỉ vật ở xa.
Tủ lạnh ở trong bếp.|The refrigerator is in the kitchen.|“In the kitchen” chỉ vị trí trong nhà bếp.
Đây là một chiếc ti vi.|This is a television.|“Television” là ti vi; mạo từ “a” đứng trước danh từ số ít.
Chúng tôi xem ti vi trong phòng khách.|We watch television in the living room.|“Watch television” là xem ti vi; “in” chỉ phòng.
''',
    "a1-11-04": '''
Quyển sách ở trên bàn.|The book is on the table.|“On” chỉ vật nằm trên bề mặt bàn.
Chiếc ghế ở dưới bàn.|The chair is under the table.|“Under” chỉ vị trí phía dưới.
Chiếc đèn ở cạnh giường.|The lamp is next to the bed.|“Next to” nghĩa là bên cạnh.
Ghế sofa ở trước cửa sổ.|The sofa is in front of the window.|“In front of” chỉ vị trí phía trước.
Chiếc bàn ở sau ghế sofa.|The table is behind the sofa.|“Behind” nghĩa là phía sau.
Kệ sách ở giữa hai cửa sổ.|The bookshelf is between the two windows.|“Between” dùng khi đồ vật ở giữa hai vị trí.
Chiếc gương ở trên tường.|The mirror is on the wall.|“On the wall” chỉ gương được treo trên tường.
Đồng hồ ở phía trên cửa.|The clock is above the door.|“Above” chỉ vị trí cao hơn và không nhất thiết chạm vào vật dưới.
Đôi giày ở gần cửa.|The shoes are near the door.|“Shoes” số nhiều đi với “are”; “near” nghĩa là gần.
Áo khoác ở trong tủ.|The coat is in the wardrobe.|“In” chỉ vị trí bên trong tủ.
Điều khiển ở trên ghế sofa.|The remote is on the sofa.|“Remote” là điều khiển; “on” chỉ trên ghế.
Chiếc cốc ở cạnh đĩa.|The cup is beside the plate.|“Beside” nghĩa là ở ngay bên cạnh.
Chìa khóa ở trong ngăn kéo.|The keys are in the drawer.|“Keys” số nhiều nên dùng “are”; “drawer” là ngăn kéo.
Tủ lạnh ở bên trái bếp nấu.|The refrigerator is to the left of the stove.|“To the left of” chỉ vị trí bên trái.
Bồn rửa ở bên phải bếp nấu.|The sink is to the right of the stove.|“To the right of” chỉ vị trí bên phải.
Có một chiếc ghế trước bàn làm việc.|There is a chair in front of the desk.|“There is” giới thiệu một vật; “in front of” chỉ phía trước.
Bức tranh treo phía trên ghế sofa.|The picture hangs above the sofa.|“Hangs” nghĩa là treo; “above” chỉ phía trên.
Đèn ngủ ở trên tủ đầu giường.|The bedside lamp is on the nightstand.|“Nightstand” là tủ đầu giường; “on” chỉ trên mặt tủ.
Chiếc bàn nhỏ ở góc phòng.|The small table is in the corner of the room.|“In the corner of” chỉ vị trí ở góc phòng.
Chiếc thảm nằm dưới bàn.|The rug is under the table.|“Under the table” chỉ vị trí của thảm phía dưới bàn.
''',
    "a1-11-05": '''
Đây là phòng ngủ của tôi.|This is my bedroom.|“My bedroom” là phòng ngủ của tôi; “this is” dùng giới thiệu.
Phòng ngủ của tôi nhỏ nhưng sáng.|My bedroom is small but bright.|“But” nối hai đặc điểm khác nhau; “bright” là sáng.
Có một chiếc giường trong phòng.|There is a bed in the room.|“There is” giới thiệu một vật hiện có.
Giường của tôi ở cạnh cửa sổ.|My bed is next to the window.|“Next to” chỉ vị trí bên cạnh.
Trên giường có hai chiếc gối.|There are two pillows on the bed.|“There are” đi với “two pillows” số nhiều.
Chăn của tôi màu xanh.|My blanket is blue.|“Blanket” là chăn; “is blue” chỉ màu.
Tôi có một chiếc bàn học nhỏ.|I have a small desk.|“Small” đứng trước “desk” để tả kích thước.
Chiếc bàn học ở gần cửa.|The desk is near the door.|“Near” nghĩa là gần; “the door” là cửa cụ thể.
Có một chiếc đèn trên bàn học.|There is a lamp on the desk.|“On the desk” chỉ vị trí trên mặt bàn.
Sách của tôi ở trên kệ.|My books are on the shelf.|“Books” số nhiều nên dùng “are”.
Kệ sách ở bên trái giường.|The bookshelf is to the left of the bed.|“To the left of” chỉ vị trí bên trái.
Tủ quần áo ở bên phải cửa.|The wardrobe is to the right of the door.|“To the right of” chỉ vị trí bên phải.
Tôi để quần áo trong tủ.|I keep my clothes in the wardrobe.|“Keep” là cất giữ; “in” chỉ bên trong.
Có một tấm thảm trên sàn.|There is a rug on the floor.|“There is” giới thiệu một tấm thảm; “on the floor” chỉ trên sàn.
Tấm thảm có màu vàng.|The rug is yellow.|“The rug” chỉ tấm thảm đã nhắc; “yellow” là màu vàng.
Tôi treo một bức tranh trên tường.|I hang a picture on the wall.|“Hang” là treo; “on the wall” chỉ vị trí.
Bức tranh ở phía trên giường.|The picture is above the bed.|“Above” chỉ vị trí cao hơn giường.
Cửa sổ phòng tôi khá lớn.|The window in my room is quite large.|“In my room” bổ nghĩa cho “the window”; “quite” là khá.
Buổi sáng, ánh nắng chiếu vào phòng.|In the morning, sunlight comes into the room.|“Comes into” chỉ ánh sáng đi từ ngoài vào trong.
Tôi thích phòng ngủ của mình.|I like my bedroom.|“My” chỉ sở hữu; “like” diễn tả sự yêu thích.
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
