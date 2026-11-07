import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-16-15": '''
Hôm nay nơi bạn sống có nắng không?|Is it sunny where you live today?|“Where you live” chỉ nơi ở; đảo “is” để hỏi thời tiết.
Có, hôm nay trời nắng đẹp.|Yes, it's sunny and pleasant today.|“Sunny and pleasant” là nắng dễ chịu.
Bạn thường làm gì vào ngày nắng?|What do you usually do on sunny days?|“Usually” hỏi thói quen; “on sunny days” chỉ ngày nắng.
Tôi thường đạp xe đến công viên.|I usually cycle to the park.|“Cycle to” là đạp xe đến; “usually” chỉ thói quen.
Bạn đi cùng ai?|Who do you go with?|“Who ... with” hỏi người đi cùng; giới từ ở cuối câu tự nhiên.
Tôi đi cùng em trai.|I go with my younger brother.|“With” chỉ người đi cùng.
Hai bạn làm gì ở công viên?|What do you two do at the park?|“You two” chỉ hai người; “at the park” chỉ địa điểm.
Chúng tôi chơi cầu lông dưới bóng cây.|We play badminton in the shade of the trees.|“In the shade of” là dưới bóng mát của cây.
Hãy nhớ mang nước.|Remember to bring water.|“Remember to” là nhớ làm việc gì; “bring” là mang theo.
Tất nhiên, tôi luôn mang một chai nước.|Of course. I always bring a water bottle.|“Always” chỉ thói quen; “water bottle” là chai nước.
Mùa hè ở nơi bạn sống thế nào?|What is summer like where you live?|“What ... like” hỏi đặc điểm; “where you live” chỉ địa điểm.
Mùa hè thường nóng và có mưa.|Summer is usually hot and rainy.|“Usually” chỉ thường xảy ra; “hot and rainy” là nóng và có mưa.
Buổi sáng mùa hè có nắng không?|Is it sunny on summer mornings?|“On summer mornings” chỉ các buổi sáng mùa hè.
Có, nhưng buổi chiều có thể mưa.|Yes, but it may rain in the afternoon.|“But” nối hai ý; “may rain” chỉ khả năng mưa.
Vậy bạn đi công viên lúc nào?|So when do you go to the park?|“So” nối với thông tin trước; “when” hỏi thời gian.
Tôi đi vào buổi sáng khi trời chưa nóng lắm.|I go in the morning when it isn't too hot.|“When” chỉ lúc; “too hot” là nóng quá.
Mùa đông ở chỗ bạn có lạnh không?|Is winter cold where you live?|“Where you live” giới hạn nơi đang hỏi.
Có, tôi mặc áo khoác vào mùa đông.|Yes, I wear a coat in winter.|“In winter” chỉ mùa; “wear a coat” là mặc áo khoác.
Bạn thích thời tiết nào nhất?|What kind of weather do you like best?|“What kind of weather” hỏi kiểu thời tiết; “best” là thích nhất.
Tôi thích ngày nắng mát vì có thể chơi ngoài trời.|I like cool, sunny days because I can play outside.|“Because” nêu lý do; “can play” là có thể chơi.
''',
    "a1-17-01": '''
Đây là một công viên.|This is a park.|“A park” là một công viên; “this is” giới thiệu nơi gần.
Mọi người đi bộ trong công viên.|People walk in the park.|“In the park” chỉ địa điểm bên trong công viên.
Đây là một thư viện.|This is a library.|“Library” là thư viện; “a” đứng trước danh từ số ít.
Tôi mượn sách ở thư viện.|I borrow books from the library.|“Borrow ... from” là mượn từ một nơi.
Đây là một bệnh viện.|This is a hospital.|“Hospital” là bệnh viện; “a” đứng trước danh từ số ít.
Bác sĩ làm việc ở bệnh viện.|Doctors work at the hospital.|“Doctors” số nhiều đi với “work”; “at” chỉ nơi làm việc.
Đây là một trường học.|This is a school.|“School” là trường học; “this” chỉ nơi đang nói đến.
Trẻ em học ở trường.|Children learn at school.|“Children” là số nhiều của “child”; “at school” chỉ nơi.
Đây là một bưu điện.|This is a post office.|“Post office” là bưu điện.
Tôi gửi thư ở bưu điện.|I send a letter at the post office.|“At the post office” chỉ nơi gửi thư.
Đây là một ngân hàng.|This is a bank.|“Bank” là ngân hàng; “a” chỉ một địa điểm.
Mẹ tôi đến ngân hàng vào thứ Hai.|My mother goes to the bank on Monday.|“Goes to” chỉ đến nơi; “on Monday” chỉ ngày.
Đây là một siêu thị.|This is a supermarket.|“Supermarket” là siêu thị.
Chúng tôi mua đồ ăn ở siêu thị.|We buy food at the supermarket.|“Buy food” là mua đồ ăn; “at” chỉ nơi mua.
Đây là một nhà ga.|This is a train station.|“Train station” là nhà ga tàu hỏa.
Tàu dừng ở nhà ga.|Trains stop at the station.|“Trains” số nhiều đi với “stop”; “at” chỉ địa điểm.
Đây là một trạm xe buýt.|This is a bus stop.|“Bus stop” là trạm dừng xe buýt.
Tôi chờ xe buýt ở trạm.|I wait for the bus at the stop.|“Wait for” là chờ; “at the stop” chỉ nơi.
Đây là một bảo tàng.|This is a museum.|“Museum” là bảo tàng; “a” chỉ một nơi.
Tôi xem tranh ở bảo tàng.|I look at paintings in the museum.|“Look at” là xem; “in the museum” chỉ bên trong bảo tàng.
''',
    "a1-17-02": '''
Tôi có thể mua bánh mì ở đâu?|Where can I buy bread?|“Where” hỏi nơi mua; sau “can” dùng “buy” nguyên mẫu.
Bạn có thể mua bánh mì ở tiệm bánh.|You can buy bread at the bakery.|“At the bakery” là ở tiệm bánh; “can buy” là có thể mua.
Tôi mua rau ở đâu?|Where do I buy vegetables?|“Where” hỏi địa điểm; “do I buy” là tôi mua ở đâu.
Bạn có thể mua rau ở chợ.|You can buy vegetables at the market.|“At the market” chỉ nơi bán rau.
Siêu thị có bán sữa không?|Does the supermarket sell milk?|Sau “does” dùng động từ nguyên mẫu “sell”.
Có, sữa ở quầy đồ uống.|Yes, the milk is in the drinks section.|“In the drinks section” chỉ khu vực bán đồ uống.
Tôi có thể mua thuốc ở đâu?|Where can I buy medicine?|“Can I buy” hỏi nơi có thể mua; “medicine” không đếm được.
Bạn có thể đến hiệu thuốc.|You can go to the pharmacy.|“Pharmacy” là hiệu thuốc; “go to” chỉ đến nơi.
Tôi cần một cuốn vở mới.|I need a new notebook.|“A new notebook” là một cuốn vở mới; tính từ đứng trước danh từ.
Hiệu sách ở đâu?|Where is the bookstore?|“Where” hỏi vị trí; “bookstore” là hiệu sách.
Hiệu sách ở cạnh thư viện.|The bookstore is next to the library.|“Next to” nghĩa là ở cạnh.
Bạn có thể mua vở ở đó.|You can buy a notebook there.|“There” thay cho hiệu sách vừa nhắc.
Tôi muốn mua trái cây.|I want to buy fruit.|“Want to buy” là muốn mua; “fruit” nói chung về trái cây.
Quầy trái cây ở đầu chợ.|The fruit stall is at the front of the market.|“Fruit stall” là quầy trái cây; “at the front of” là phía đầu.
Chúng ta mua quần áo ở đâu?|Where do we buy clothes?|“Where” hỏi nơi; “clothes” là quần áo số nhiều.
Chúng ta mua quần áo ở cửa hàng đó.|We buy clothes at that store.|“That store” chỉ cửa hàng cụ thể đã biết.
Bố tôi mua báo ở quầy gần trạm xe buýt.|My father buys a newspaper at the stand near the bus stop.|“Near the bus stop” xác định quầy bán báo.
Tôi có thể mua nước ở đây không?|Can I buy water here?|“Here” chỉ nơi đang đứng; “can I” hỏi khả năng.
Có, cửa hàng này bán nước.|Yes, this store sells water.|“Sells” đi với “this store” số ít.
Hãy hỏi người bán trước khi tìm món đồ.|Ask the shop assistant before looking for the item.|“Before looking for” chỉ hỏi trước khi tìm; “item” là món đồ.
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
