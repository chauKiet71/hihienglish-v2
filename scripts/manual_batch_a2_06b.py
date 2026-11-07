import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-06-03": '''
Hãy dùng các tòa nhà làm mốc khi chỉ đường.|Use the buildings as landmarks when giving directions.|“Landmarks” là các mốc dễ nhận biết; “giving directions” là chỉ đường.
Hiệu thuốc nằm cạnh ngân hàng.|The pharmacy is next to the bank.|“Next to” nghĩa là sát bên.
Rạp chiếu phim ở đối diện siêu thị.|The cinema is opposite the supermarket.|“Opposite” nghĩa là đối diện qua đường.
Bưu điện nằm giữa quán cà phê và cửa hàng sách.|The post office is between the café and the bookshop.|“Between” chỉ vị trí ở giữa hai nơi.
Bạn sẽ thấy một cây cầu nhỏ trước công viên.|You'll see a small bridge before the park.|“Before the park” nghĩa là trước khi đến công viên.
Hãy rẽ trái ngay sau cây cầu.|Turn left just after the bridge.|“Just after” xác định chỗ rẽ ngay sau mốc.
Trường học có cổng màu xanh.|The school has a blue gate.|“Has” nêu đặc điểm; “blue gate” là cổng xanh.
Cổng đó dễ nhận ra từ xa.|That gate is easy to spot from far away.|“Easy to spot” nghĩa là dễ nhận ra.
Đi qua trạm xe buýt rồi tiếp tục đi thẳng.|Go past the bus stop and keep going straight.|“Go past” là đi qua; “keep going straight” là tiếp tục thẳng.
Thư viện là tòa nhà thứ hai bên phải.|The library is the second building on the right.|“Second building” là tòa nhà thứ hai; “on the right” chỉ bên phải.
Nếu thấy bệnh viện, bạn đã đi quá xa.|If you see the hospital, you've gone too far.|“If” nêu dấu hiệu; “too far” là quá xa.
Hãy quay lại ngã tư có đèn giao thông.|Go back to the intersection with traffic lights.|“Go back to” là quay lại; “with” nêu đặc điểm ngã tư.
Ở góc đường có một tiệm bánh nhỏ.|There's a small bakery on the corner.|“There is” chỉ sự tồn tại; “on the corner” là góc đường.
Rẽ phải tại tiệm bánh.|Turn right at the bakery.|“At the bakery” lấy tiệm bánh làm mốc rẽ.
Đường vào bảo tàng nằm sau hàng cây.|The path to the museum is behind the row of trees.|“Behind” nghĩa là phía sau; “row of trees” là hàng cây.
Bạn có thể thấy một bức tượng ở lối vào.|You can see a statue at the entrance.|“Statue” là bức tượng; “at the entrance” là ở lối vào.
Lối đi bộ bắt đầu cạnh bức tượng.|The walking path starts beside the statue.|“Beside” là cạnh; “starts” chỉ điểm bắt đầu.
Hãy theo các biển chỉ dẫn màu vàng.|Follow the yellow signs.|“Follow” là đi theo; “signs” là biển chỉ dẫn.
Biển cuối cùng chỉ về phía nhà ga.|The last sign points toward the train station.|“Points toward” nghĩa là chỉ hướng đến.
Khi thấy nhà ga, bạn đã gần đến nơi.|When you see the station, you're almost there.|“Almost there” nghĩa là sắp đến nơi.
''',
    "a2-06-04": '''
Từ đây đến bến xe bao xa?|How far is it from here to the bus station?|“How far” hỏi khoảng cách; “from ... to” chỉ hai điểm.
Nó cách đây khoảng một cây số.|It's about one kilometer from here.|“About” là khoảng; “from here” lấy vị trí hiện tại làm mốc.
Tôi có thể đi bộ quãng đó không?|Can I walk that distance?|“That distance” thay cho khoảng một cây số vừa nêu.
Có, đường đi khá bằng phẳng.|Yes, the route is quite flat.|“Quite flat” là khá bằng phẳng; “route” là tuyến đường.
Khách sạn cách bãi biển bao xa?|How far is the hotel from the beach?|“How far” hỏi khoảng cách giữa khách sạn và bãi biển.
Chỉ khoảng năm trăm mét thôi.|It's only about five hundred meters.|“Only about” nhấn mạnh khoảng cách không xa.
Bảo tàng ở gần hay xa ga tàu?|Is the museum close to the train station or far away?|“Close to ... or far away” đưa hai lựa chọn khoảng cách.
Bảo tàng cách ga khoảng ba dãy nhà.|The museum is about three blocks from the station.|“Three blocks from” là cách ba dãy nhà.
Tôi muốn biết công viên cách trường bao xa.|I want to know how far the park is from the school.|Câu hỏi gián tiếp dùng trật tự “the park is”.
Công viên nằm ngay đối diện trường.|The park is right across from the school.|“Right across from” nghĩa là ngay đối diện.
Từ quán cà phê đến thư viện có xa không?|Is it far from the café to the library?|“Far from ... to” hỏi khoảng cách giữa hai nơi.
Không, chúng chỉ cách nhau một con phố.|No, they're only one street apart.|“One street apart” là cách nhau một con phố.
Từ nhà tôi đến chợ là hai cây số.|It's two kilometers from my house to the market.|“It's ... from ... to” nêu khoảng cách giữa hai nơi.
Từ chợ đến bưu điện còn bao xa?|How much farther is it from the market to the post office?|“How much farther” hỏi còn bao xa nữa.
Đi thêm khoảng ba trăm mét.|It's about another three hundred meters.|“Another” nghĩa là thêm nữa; “meters” là mét.
Nhà ga có gần trung tâm thành phố không?|Is the station near the city center?|“Near” hỏi vị trí có gần không.
Không, nhà ga cách trung tâm gần năm cây số.|No, the station is almost five kilometers from the center.|“Almost five kilometers” là gần năm cây số.
Vậy đi xe buýt có lẽ dễ hơn.|Then taking the bus may be easier.|“Then” nêu kết luận; “may be” chỉ khả năng.
Hãy kiểm tra bản đồ để biết khoảng cách chính xác.|Check the map for the exact distance.|“Exact distance” là khoảng cách chính xác.
Biển chỉ đường ghi còn hai cây số.|The road sign says two kilometers to go.|“Says” dùng với nội dung trên biển; “to go” là còn phải đi.
''',
    "a2-06-05": '''
Đi bộ đến thư viện mất bao lâu?|How long does it take to walk to the library?|Mẫu “How long does it take” hỏi thời gian cần thiết.
Đi bộ mất khoảng mười phút.|It takes about ten minutes on foot.|“On foot” nghĩa là đi bộ; “about” là khoảng.
Nếu đi chậm, tôi cần thêm năm phút.|If I walk slowly, I need five more minutes.|“If” nêu điều kiện; “five more minutes” là thêm năm phút.
Từ khách sạn đến biển đi bộ mất bao lâu?|How long is the walk from the hotel to the beach?|“How long is the walk” hỏi thời lượng đi bộ.
Chỉ mất khoảng bảy phút thôi.|It's only about a seven-minute walk.|“Seven-minute walk” là quãng đi bộ bảy phút.
Bạn đi bộ đến trường mỗi sáng mất bao lâu?|How long does it take you to walk to school each morning?|“How long does it take you” hỏi thời gian một người cần.
Tôi thường mất mười hai phút.|It usually takes me twelve minutes.|Mẫu “It takes me” nói thời gian cá nhân cần.
Hôm nay tôi mất lâu hơn vì trời mưa.|It took longer today because it rained.|“Took longer” là mất nhiều thời gian hơn; “because” nêu lý do.
Đi bộ từ trạm xe đến bảo tàng mất mấy phút?|How many minutes does it take to walk from the stop to the museum?|“How many minutes” hỏi số phút; “to walk” xác định đi bộ.
Đi bộ khoảng hai mươi phút.|It's about twenty minutes on foot.|“On foot” xác định phương thức đi bộ.
Chúng ta có kịp đến đó trước giờ đóng cửa không?|Can we get there before it closes?|“Before it closes” chỉ hạn chót đến nơi.
Có, bảo tàng còn mở thêm một tiếng.|Yes, the museum is open for another hour.|“For another hour” nghĩa là còn mở thêm một tiếng.
Đi bộ đến quán ăn hay đi xe buýt nhanh hơn?|Is it faster to walk to the restaurant or take the bus?|“Faster” so sánh tốc độ hai cách đi.
Đi bộ nhanh hơn vì xe buýt phải chờ.|Walking is faster because we'd have to wait for the bus.|“Because” nêu lý do; “have to wait” là phải chờ.
Nếu đi bộ, chúng ta đến sau khoảng mười lăm phút.|If we walk, we'll arrive in about fifteen minutes.|“In about fifteen minutes” nghĩa là khoảng mười lăm phút nữa.
Tôi cần rời nhà lúc mấy giờ để đi bộ kịp?|What time should I leave home to walk there on time?|“To ... on time” nêu mục đích đến đúng giờ.
Hãy rời nhà lúc tám giờ bốn mươi lăm.|Leave home at eight forty-five.|Câu mệnh lệnh “leave” dùng để đưa chỉ dẫn.
Cuộc hẹn bắt đầu lúc chín giờ.|The meeting starts at nine.|Thì hiện tại diễn tả giờ đã ấn định.
Như vậy bạn có mười lăm phút đi bộ.|That gives you fifteen minutes to walk.|“Gives you” ở đây là cho đủ khoảng thời gian.
Nếu cần nghỉ giữa đường, hãy đi sớm hơn.|If you need a break on the way, leave earlier.|“If” nêu tình huống; “earlier” là sớm hơn.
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
