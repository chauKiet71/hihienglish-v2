import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-17-03": '''
Trường tôi ở gần nhà.|My school is near my home.|“Near” nghĩa là gần; “my home” chỉ nhà của tôi.
Tôi đi bộ đến trường mỗi sáng.|I walk to school every morning.|“Walk to” là đi bộ đến; “every morning” chỉ thói quen.
Tôi rời nhà lúc bảy giờ.|I leave home at seven.|“Leave home” nghĩa là rời nhà; “at seven” chỉ giờ.
Đầu tiên, tôi rẽ trái ở cổng.|First, I turn left at the gate.|“First” chỉ bước đầu; “turn left” là rẽ trái.
Tôi đi thẳng qua công viên.|I go straight past the park.|“Go straight” là đi thẳng; “past” là đi ngang qua.
Trạm xe buýt ở bên phải tôi.|The bus stop is on my right.|“On my right” chỉ phía bên phải người đi.
Tôi qua đường ở vạch sang đường.|I cross at the crosswalk.|“Cross at the crosswalk” là sang đường tại vạch dành cho người đi bộ.
Tôi luôn nhìn hai bên trước khi qua.|I always look both ways before crossing.|“Before crossing” chỉ nhìn trước khi sang đường.
Sau đó tôi rẽ phải ở hiệu sách.|Then I turn right at the bookstore.|“Then” chỉ bước kế tiếp; “turn right” là rẽ phải.
Trường ở đối diện thư viện.|The school is opposite the library.|“Opposite” nghĩa là ở phía đối diện.
Tôi đến trường trong mười phút.|I get to school in ten minutes.|“In ten minutes” chỉ thời gian cần để đi đến trường.
Bạn đi đường nào đến trường?|Which way do you go to school?|“Which way” hỏi đường đi; “go to school” là đi học.
Tôi đi theo đường lớn.|I take the main road.|“Take the main road” là đi theo đường chính.
Tôi đi qua một tiệm bánh.|I pass a bakery.|“Pass” nghĩa là đi ngang qua; “a bakery” là tiệm bánh.
Sau tiệm bánh là bưu điện.|The post office is after the bakery.|“After” chỉ thứ tự các nơi trên đường đi.
Tôi rẽ trái ở bưu điện.|I turn left at the post office.|“At the post office” chỉ mốc rẽ.
Trường nằm cuối con phố.|The school is at the end of the street.|“At the end of” là ở cuối; “street” là con phố.
Hôm nay mẹ đưa tôi đến trường.|Today my mother takes me to school.|“Takes me to” là đưa tôi đến; “today” chỉ hôm nay.
Chúng tôi đi xe đạp theo cùng con đường.|We cycle along the same road.|“Along” là dọc theo; “the same road” là cùng con đường.
Tôi biết rõ đường đến trường.|I know the way to school well.|“The way to school” là đường đến trường; “well” là rõ.
''',
    "a1-17-04": '''
Gần nhà tôi có một công viên.|There is a park near my home.|“There is” giới thiệu một nơi; “near” nghĩa là gần.
Tôi đi bộ ở công viên mỗi chiều.|I walk in the park every afternoon.|“Every afternoon” chỉ thói quen; “in the park” chỉ nơi.
Hiệu sách ở cạnh công viên.|The bookstore is next to the park.|“Next to” nghĩa là ở cạnh.
Tôi mua vở ở hiệu sách.|I buy notebooks at the bookstore.|“At the bookstore” là ở hiệu sách; “notebooks” là vở.
Đối diện nhà tôi là một tiệm bánh.|There is a bakery opposite my house.|“Opposite” nghĩa là đối diện; “there is” giới thiệu một nơi.
Buổi sáng tôi ngửi thấy mùi bánh mì.|In the morning, I smell bread.|“In the morning” chỉ thời gian; “smell” là ngửi thấy mùi.
Trạm xe buýt ở cuối con phố.|The bus stop is at the end of the street.|“At the end of the street” là ở cuối con phố.
Mẹ tôi đón xe buýt ở đó.|My mother catches the bus there.|“Catches the bus” là lên xe buýt; “there” chỉ trạm.
Thư viện ở gần trường tôi.|The library is near my school.|“Near my school” chỉ vị trí gần trường.
Tôi đến thư viện vào thứ Sáu.|I go to the library on Fridays.|“On Fridays” chỉ các ngày thứ Sáu.
Siêu thị cách nhà tôi hai con phố.|The supermarket is two blocks from my home.|“Two blocks from” chỉ khoảng cách hai dãy phố.
Bố mẹ tôi mua thức ăn ở siêu thị.|My parents buy food at the supermarket.|“Parents” số nhiều đi với “buy”; “at” chỉ nơi mua.
Có một hiệu thuốc gần siêu thị.|There is a pharmacy near the supermarket.|“Pharmacy” là hiệu thuốc; “near” là gần.
Bệnh viện ở xa nhà tôi hơn.|The hospital is farther from my home.|“Farther” là xa hơn khi nói khoảng cách.
Nhà hàng ở phía sau chợ.|The restaurant is behind the market.|“Behind” nghĩa là ở phía sau.
Chúng tôi ăn ở đó vào Chủ nhật.|We eat there on Sundays.|“There” thay cho nhà hàng; “on Sundays” chỉ thói quen.
Bạn có sống gần nhà ga không?|Do you live near the train station?|“Do you live” hỏi nơi ở; “near” là gần.
Không, nhà ga ở bên kia thành phố.|No, the train station is across town.|“Across town” nghĩa là ở phía bên kia thành phố.
Khu tôi ở có nhiều nơi tiện lợi.|My neighborhood has many useful places.|“Neighborhood” là khu phố; “has” đi với chủ ngữ số ít.
Tôi thích sống gần công viên.|I like living near the park.|“Like living” là thích sống; “near” chỉ vị trí gần.
''',
    "a1-17-05": '''
Biển này ghi “Bệnh viện”.|This sign says “Hospital”.|“This sign says” dùng để đọc chữ trên biển chỉ dẫn.
Mũi tên chỉ sang trái.|The arrow points left.|“Points left” nghĩa là mũi tên chỉ về bên trái.
Hãy rẽ trái để đến bệnh viện.|Turn left to get to the hospital.|“To get to” nêu mục đích rẽ trái.
Biển kia ghi “Thư viện”.|That sign says “Library”.|“That” chỉ biển ở xa; “says” dẫn chữ trên biển.
Thư viện ở phía bên phải.|The library is on the right.|“On the right” chỉ vị trí bên phải.
Biển màu xanh chỉ đến công viên.|The blue sign points to the park.|“Points to” chỉ hướng dẫn đến địa điểm.
Hãy đi thẳng theo biển chỉ dẫn.|Go straight and follow the sign.|“Go straight” là đi thẳng; “follow” là đi theo.
Biển “Lối vào” ở phía trước.|The “Entrance” sign is ahead.|“Entrance” là lối vào; “ahead” là phía trước.
Chúng ta vào ở cửa này.|We go in through this door.|“Through this door” chỉ lối đi qua cửa.
Biển “Lối ra” ở cạnh cầu thang.|The “Exit” sign is next to the stairs.|“Exit” là lối ra; “next to” là cạnh.
Hãy nhìn biển “Trạm xe buýt”.|Look at the “Bus Stop” sign.|“Look at” là nhìn; “Bus Stop” là trạm xe buýt.
Xe buýt dừng ở đây.|The bus stops here.|“Stops” đi với chủ ngữ số ít; “here” là ở đây.
Biển “Bưu điện” chỉ về phía trước.|The “Post Office” sign points ahead.|“Points ahead” là chỉ về phía trước.
Chúng ta đi thẳng thêm một con phố.|We go straight for one more block.|“One more block” nghĩa là thêm một dãy phố.
Biển này ghi “Không đỗ xe”.|This sign says “No Parking”.|“No Parking” là cấm đỗ xe.
Chúng ta không thể đỗ xe ở đây.|We can't park here.|“Can't” là không được hoặc không thể; “park” là đỗ xe.
Biển “Qua đường” ở gần đèn giao thông.|The “Crosswalk” sign is near the traffic light.|“Crosswalk” là vạch sang đường; “near” là gần.
Hãy sang đường ở vạch dành cho người đi bộ.|Cross at the crosswalk.|“Cross at” chỉ nơi sang đường an toàn.
Biển chỉ dẫn giúp chúng ta tìm đường.|Signs help us find our way.|“Help us find” là giúp tìm; “our way” là đường đi.
Tôi đọc biển trước khi rẽ.|I read the sign before I turn.|“Before” chỉ đọc biển trước khi rẽ.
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
