import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-06-09": '''
Con đường chính đang được sửa chữa.|The main road is under repair.|“Under repair” nghĩa là đang được sửa chữa.
Hôm nay chúng ta không thể đi qua đó.|We can't go that way today.|“Can't” là không thể; “that way” chỉ đường chính.
Có đường nào khác đến bưu điện không?|Is there another way to the post office?|“Another way” là đường khác; “is there” hỏi có hay không.
Có, bạn có thể đi qua khu chợ.|Yes, you can go through the market.|“Go through” nghĩa là đi xuyên qua khu chợ.
Đường này dài hơn nhưng dễ đi.|This route is longer but easier to follow.|“Longer” so sánh độ dài; “but” nối hai đặc điểm.
Hãy rẽ trái trước cửa hàng sách.|Turn left before the bookshop.|“Before the bookshop” xác định nơi rẽ.
Sau đó đi thẳng đến khu chợ.|Then go straight to the market.|“Then” chỉ bước tiếp theo; “go straight” là đi thẳng.
Đi qua khu chợ đến cổng phía sau.|Walk through the market to the back gate.|“Through” là xuyên qua; “back gate” là cổng sau.
Từ cổng sau, rẽ phải vào phố nhỏ.|From the back gate, turn right onto the small street.|“From” chỉ điểm bắt đầu; “turn right onto” là rẽ phải vào.
Bưu điện sẽ ở cuối phố đó.|The post office will be at the end of that street.|“At the end of” nghĩa là ở cuối phố.
Đường qua công viên có ngắn hơn không?|Is the route through the park shorter?|“Shorter” hỏi so sánh độ dài; “through” là đi qua.
Có, nhưng cổng công viên đóng lúc sáu giờ.|Yes, but the park gate closes at six.|“But” nêu hạn chế; thì hiện tại nói giờ đóng cửa.
Hiện giờ đã sáu giờ mười rồi.|It's already ten past six.|“Already” là đã rồi; “ten past six” là sáu giờ mười.
Vậy chúng ta nên đi qua khu chợ.|Then we should go through the market.|“Should” nêu lựa chọn hợp lý; “then” rút kết luận.
Nếu bạn đi xe đạp, hãy dùng đường ven sông.|If you're cycling, take the road by the river.|“If” nêu điều kiện; “by the river” là ven sông.
Đường ven sông rộng hơn và ít xe hơn.|The riverside road is wider and has less traffic.|“Wider” và “less traffic” so sánh hai đặc điểm.
Nó cũng có một làn riêng cho xe đạp.|It also has a bike lane.|“Also” là cũng; “bike lane” là làn xe đạp.
Tôi sẽ chọn đường đó khi đạp xe.|I'll take that route when I cycle.|“When” nêu tình huống; “take that route” là chọn đường.
Hãy kiểm tra biển chỉ dẫn vì có một chỗ rẽ mới.|Check the signs because there's a new turn.|“Because” nêu lý do cần kiểm tra; “signs” là biển.
Nếu thấy khó, bạn có thể hỏi thêm ở quầy thông tin.|If you're unsure, you can ask at the information desk.|“If” nêu tình huống; “information desk” là quầy thông tin.
''',
    "a2-06-10": '''
Xin lỗi, bạn có thể giúp tôi tìm đường không?|Excuse me, could you help me find my way?|“Could you” nhờ lịch sự; “find my way” là tìm đường.
Tôi muốn đến trung tâm thể thao.|I want to get to the sports center.|“Get to” là đến nơi; “sports center” là trung tâm thể thao.
Từ đây tôi nên đi hướng nào?|Which way should I go from here?|“Which way” hỏi hướng; “from here” là từ đây.
Tôi có cần băng qua đường không?|Do I need to cross the street?|“Cross the street” là băng qua đường; “need to” hỏi cần không.
Tôi nên rẽ ở ngã tư đầu hay ngã tư thứ hai?|Should I turn at the first or second intersection?|“First or second” đưa hai ngã tư để chọn.
Bạn có thể nói chậm hơn một chút không?|Could you speak a little more slowly?|“Could you” yêu cầu lịch sự; “more slowly” là chậm hơn.
Tôi chưa nghe rõ tên con đường.|I didn't catch the street name.|“Didn't catch” là chưa nghe rõ; “street name” là tên đường.
Tên đường đó viết như thế nào?|How do you spell that street name?|“How do you spell” hỏi cách đánh vần.
Có một tòa nhà nào dễ nhận ra ở gần đó không?|Is there an easy-to-spot building nearby?|“Is there” hỏi có mốc nào; “nearby” là gần đó.
Tôi có thấy một siêu thị ở bên trái.|I can see a supermarket on my left.|“On my left” chỉ vị trí so với người hỏi.
Tôi đi qua siêu thị rồi đúng không?|I go past the supermarket, right?|“Right?” dùng để xác nhận hướng đi.
Sau đó tôi làm gì?|What do I do after that?|“After that” hỏi bước tiếp theo.
Từ đó đến nơi còn xa không?|Is it far from there?|“Far from there” hỏi khoảng cách từ mốc vừa nói.
Tôi mất bao lâu nếu đi bộ?|How long will it take me on foot?|“How long will it take me” hỏi thời gian; “on foot” là đi bộ.
Tôi có thể đi xe buýt thay vì đi bộ không?|Can I take a bus instead of walking?|“Instead of” nói lựa chọn thay thế.
Trạm xe gần nhất ở đâu?|Where is the nearest bus stop?|“Nearest” là gần nhất; “where” hỏi vị trí.
Xe buýt nào đi đến trung tâm thể thao?|Which bus goes to the sports center?|“Which bus” hỏi tuyến xe; “goes” đi với “bus” số ít.
Bạn có thể chỉ đường trên bản đồ của tôi không?|Could you show me the route on my map?|“Could you” nhờ lịch sự; “route” là tuyến đường.
Để tôi nhắc lại xem mình hiểu đúng chưa.|Let me repeat it to make sure I understood.|“Make sure” là chắc chắn; “repeat it” là nhắc lại.
Cảm ơn bạn, giờ tôi biết phải đi đâu.|Thank you. Now I know where to go.|“Where to go” là nơi hoặc hướng cần đi.
''',
    "a2-06-11": '''
Xin lỗi, thư viện thành phố ở đâu?|Excuse me, where is the city library?|“Excuse me” mở lời lịch sự; “where” hỏi vị trí.
Thư viện cách đây khoảng mười phút đi bộ.|It's about a ten-minute walk from here.|“Ten-minute walk” là quãng đi bộ mười phút.
Tôi đi đến đó như thế nào?|How do I get there?|“How do I get there” hỏi cách đến nơi.
Hãy đi thẳng trên con đường này.|Go straight along this street.|“Go straight along” là đi thẳng theo con đường.
Tôi cần đi bao xa trước khi rẽ?|How far should I go before turning?|“How far” hỏi quãng đường; “before turning” là trước khi rẽ.
Đi đến đèn giao thông thứ hai.|Go to the second set of traffic lights.|“Second set” xác định cụm đèn thứ hai.
Sau đó tôi rẽ trái hay rẽ phải?|Then do I turn left or right?|“Then” hỏi bước tiếp; “left or right” là hai hướng.
Hãy rẽ trái tại đèn giao thông.|Turn left at the traffic lights.|“At” chỉ nơi rẽ; “turn left” là rẽ trái.
Tôi có đi qua một cây cầu không?|Do I cross a bridge?|“Cross a bridge” là đi qua cầu.
Có, bạn sẽ thấy cây cầu nhỏ sau hiệu thuốc.|Yes, you'll see a small bridge after the pharmacy.|“After the pharmacy” xác định mốc sau hiệu thuốc.
Hãy đi qua cầu và tiếp tục thẳng.|Cross the bridge and keep going straight.|“Keep going straight” là tiếp tục đi thẳng.
Thư viện nằm bên nào đường?|Which side of the street is the library on?|“Which side” hỏi bên trái hay phải.
Nó nằm bên phải, đối diện công viên.|It's on the right, opposite the park.|“Opposite” nghĩa là đối diện.
Tòa nhà thư viện có màu gì?|What color is the library building?|“What color” hỏi màu của tòa nhà.
Nó màu trắng và có cửa kính lớn.|It's white and has large glass doors.|“Has” nêu đặc điểm; “glass doors” là cửa kính.
Tôi có cần rẽ thêm lần nữa không?|Do I need to turn again?|“Again” là thêm lần nữa; “need to” hỏi sự cần thiết.
Không, sau cây cầu chỉ cần đi thẳng.|No, just go straight after the bridge.|“Just” nghĩa là chỉ cần; “after” chỉ mốc.
Để tôi nhắc lại: đi thẳng, rẽ trái rồi qua cầu.|Let me repeat that: go straight, turn left, then cross the bridge.|“Let me repeat” dùng để kiểm tra đã hiểu.
Đúng rồi, thư viện sẽ ở bên phải.|That's right. The library will be on your right.|“That's right” xác nhận; “on your right” là bên phải.
Cảm ơn bạn, lời chỉ dẫn rất rõ.|Thank you. Your directions were very clear.|“Directions” là lời chỉ đường; “clear” là rõ ràng.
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
    path = Path(__file__).resolve().parents[1] / "content" / "lessons" / lessons[lesson_id]["level"].lower() / f"{lesson_id}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(lesson_id, len(rows))
