import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-17-09": '''
Hãy xem bản đồ khu phố.|Look at the neighborhood map.|“Look at” là xem; “neighborhood map” là bản đồ khu phố.
Trường học ở giữa bản đồ.|The school is in the middle of the map.|“In the middle of” chỉ vị trí ở giữa.
Thư viện ở bên trái trường.|The library is to the left of the school.|“To the left of” nghĩa là ở bên trái.
Công viên ở bên phải trường.|The park is to the right of the school.|“To the right of” nghĩa là ở bên phải.
Nhà bạn nằm ở đâu trên bản đồ?|Where is your house on the map?|“Where” hỏi vị trí; “on the map” là trên bản đồ.
Nhà tôi ở phía dưới công viên.|My house is below the park on the map.|“Below” chỉ vị trí phía dưới trong bản đồ.
Bưu điện ở phía trên thư viện.|The post office is above the library on the map.|“Above” chỉ vị trí phía trên trên bản đồ.
Có đường nối trường với công viên.|A road connects the school and the park.|“Connects” nghĩa là nối hai địa điểm.
Hãy đi theo đường từ nhà đến trường.|Follow the road from my house to the school.|“From ... to ...” chỉ điểm đầu và điểm đến.
Tôi đi thẳng đến ngã tư.|I go straight to the intersection.|“Go straight” là đi thẳng; “intersection” là ngã tư.
Sau đó tôi rẽ trái.|Then I turn left.|“Then” chỉ bước tiếp theo; “turn left” là rẽ trái.
Tôi đi qua thư viện.|I pass the library.|“Pass” nghĩa là đi ngang qua.
Trường ở sau thư viện một con phố.|The school is one block past the library.|“One block past” là cách một dãy phố sau khi đi qua.
Hãy tìm bệnh viện trên bản đồ.|Find the hospital on the map.|“Find” là tìm; “on the map” chỉ nơi tìm.
Bệnh viện ở gần siêu thị.|The hospital is near the supermarket.|“Near” nghĩa là gần.
Trạm xe buýt nằm giữa hai nơi đó.|The bus stop is between the two places.|“Between” chỉ ở giữa hai nơi.
Mũi tên màu xanh chỉ hướng bắc.|The blue arrow points north.|“Points north” nghĩa là chỉ hướng bắc.
Chợ nằm phía nam công viên.|The market is south of the park.|“South of” chỉ vị trí về phía nam.
Bản đồ giúp tôi tìm đường.|The map helps me find my way.|“Helps me find” nghĩa là giúp tôi tìm.
Tôi đánh dấu nhà mình bằng một ngôi sao.|I mark my house with a star.|“Mark ... with” là đánh dấu bằng một ký hiệu.
''',
    "a1-17-10": '''
Tôi sống trong một khu phố yên tĩnh.|I live in a quiet neighborhood.|“Live in” chỉ nơi ở; “quiet” nghĩa là yên tĩnh.
Nhà tôi ở trên một con phố nhỏ.|My house is on a small street.|“On a street” chỉ địa chỉ theo con phố.
Đối diện nhà là một công viên.|There is a park opposite my house.|“Opposite” nghĩa là đối diện; “there is” giới thiệu nơi.
Tôi đi bộ trong công viên mỗi sáng.|I walk in the park every morning.|“Every morning” chỉ thói quen hằng ngày.
Thư viện ở cạnh công viên.|The library is next to the park.|“Next to” nghĩa là ở cạnh.
Tôi mượn truyện ở thư viện.|I borrow stories from the library.|“Borrow ... from” là mượn từ một nơi.
Một tiệm bánh nằm cuối phố.|A bakery is at the end of the street.|“At the end of” chỉ cuối phố.
Tiệm bánh mở cửa từ sáng sớm.|The bakery opens early in the morning.|“Opens” đi với chủ ngữ số ít; “early” là sớm.
Trạm xe buýt ở gần tiệm bánh.|The bus stop is near the bakery.|“Near” chỉ vị trí gần.
Mẹ tôi đi xe buýt từ đó.|My mother takes the bus from there.|“From there” nghĩa là từ nơi vừa nhắc.
Siêu thị cách nhà tôi một con phố.|The supermarket is one block from my house.|“One block from” chỉ khoảng cách một dãy phố.
Chúng tôi mua đồ ăn ở siêu thị.|We buy food at the supermarket.|“At” chỉ nơi mua; “buy food” là mua đồ ăn.
Hiệu thuốc ở cạnh siêu thị.|The pharmacy is beside the supermarket.|“Beside” nghĩa là ở cạnh.
Trường học ở phía sau khu phố.|The school is at the back of the neighborhood.|“At the back of” nghĩa là phía sau khu vực.
Tôi đi bộ đến trường trong mười phút.|I walk to school in ten minutes.|“In ten minutes” chỉ thời gian đi hết quãng đường.
Đường trong khu phố có nhiều cây.|The streets in my neighborhood have many trees.|“Streets” số nhiều đi với “have”; “in my neighborhood” chỉ khu phố.
Buổi chiều, trẻ em chơi ở sân.|In the afternoon, children play in the yard.|“In the afternoon” chỉ thời gian; “children” là số nhiều.
Hàng xóm của tôi rất thân thiện.|My neighbors are very friendly.|“Neighbors” số nhiều đi với “are”; “friendly” là thân thiện.
Tôi biết đường đến mọi nơi gần nhà.|I know the way to all the places near my home.|“The way to” là đường đến; “near my home” chỉ gần nhà.
Tôi thích khu phố của mình.|I like my neighborhood.|“My” chỉ sở hữu; “like” diễn tả sự yêu thích.
''',
    "a1-17-11": '''
Tôi nghe thấy từ “park”.|I hear the word “park”.|“Park” là công viên; “the word” giới thiệu từ nghe được.
Người nói đi bộ trong công viên.|The speaker walks in the park.|“Walks” đi với chủ ngữ số ít; “in the park” chỉ nơi.
Tôi nghe thấy từ “library”.|I hear the word “library”.|“Library” nghĩa là thư viện.
Người nói mượn sách ở thư viện.|The speaker borrows books from the library.|“Borrows ... from” là mượn từ một nơi.
Tôi nghe thấy từ “hospital”.|I hear the word “hospital”.|“Hospital” là bệnh viện.
Bác sĩ làm việc ở bệnh viện.|Doctors work at the hospital.|“Doctors” số nhiều đi với “work”.
Tôi nghe thấy từ “supermarket”.|I hear the word “supermarket”.|“Supermarket” là siêu thị.
Người nói mua sữa ở siêu thị.|The speaker buys milk at the supermarket.|“Buys” đi với chủ ngữ số ít; “at” chỉ nơi.
Tôi nghe thấy cụm từ “post office”.|I hear the phrase “post office”.|“Post office” là bưu điện; “phrase” là cụm từ.
Người nói gửi thư ở bưu điện.|The speaker sends a letter at the post office.|“Sends” đi với chủ ngữ số ít; “at” chỉ nơi.
Tôi nghe thấy từ “bakery”.|I hear the word “bakery”.|“Bakery” là tiệm bánh.
Tôi có thể mua bánh mì ở đâu?|Where can I buy bread?|“Where” hỏi nơi mua; sau “can” dùng “buy”.
Bạn có thể mua bánh mì ở tiệm bánh.|You can buy bread at the bakery.|“At the bakery” chỉ nơi mua bánh.
Tôi nghe thấy từ “pharmacy”.|I hear the word “pharmacy”.|“Pharmacy” là hiệu thuốc.
Tôi có thể mua thuốc ở đâu?|Where can I buy medicine?|“Medicine” là thuốc, thường không đếm được.
Bạn có thể mua thuốc ở hiệu thuốc.|You can buy medicine at the pharmacy.|“At the pharmacy” chỉ nơi mua thuốc.
Tôi nghe thấy từ “bookstore”.|I hear the word “bookstore”.|“Bookstore” là hiệu sách.
Người nói mua một quyển vở ở hiệu sách.|The speaker buys a notebook at the bookstore.|“A notebook” là một cuốn vở; “at” chỉ nơi.
Hãy chọn hình địa điểm bạn nghe thấy.|Choose the picture of the place you hear.|“The place you hear” xác định địa điểm cần chọn.
Hãy viết nơi có thể mua sữa.|Write down where you can buy milk.|“Write down” là ghi lại; “where” hỏi nơi mua.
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
