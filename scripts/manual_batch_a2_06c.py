import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-06-06": '''
Đây là bản đồ của khu phố chúng ta.|This is a map of our neighborhood.|“A map of” là bản đồ của; “neighborhood” là khu phố.
Chúng ta đang đứng ở chấm màu xanh.|We are standing at the blue dot.|“At the blue dot” chỉ vị trí hiện tại trên bản đồ.
Thư viện được đánh dấu bằng hình quyển sách.|The library is marked with a book symbol.|“Is marked with” nghĩa là được đánh dấu bằng.
Đường ngắn nhất đến đó đi qua công viên.|The shortest route there goes through the park.|“Shortest” là ngắn nhất; “through” là xuyên qua.
Hãy nhìn đường màu đỏ trên bản đồ.|Look at the red line on the map.|“Look at” là nhìn vào; “red line” là đường màu đỏ.
Đi theo đường đó đến cây cầu.|Follow that line to the bridge.|“Follow” là đi theo; “to the bridge” là đến cây cầu.
Sau cây cầu, rẽ phải ở ngã ba.|After the bridge, turn right at the junction.|“After” chỉ sau mốc; “junction” là ngã ba, ngã rẽ.
Bạn sẽ thấy thư viện ở bên trái.|You'll see the library on your left.|“On your left” là bên trái của người đi.
Bệnh viện là ô vuông màu trắng.|The hospital is the white square.|“White square” là ô vuông trắng trên bản đồ.
Nó nằm phía bắc của công viên.|It is north of the park.|“North of” nghĩa là ở phía bắc của.
Từ đây đến bệnh viện có hai con đường.|There are two routes from here to the hospital.|“There are” dùng với hai tuyến; “from ... to” chỉ lộ trình.
Đường phía đông rộng hơn.|The eastern route is wider.|“Wider” so sánh độ rộng; “eastern” là ở phía đông.
Nếu đi xe đạp, hãy chọn đường đó.|If you're cycling, take that route.|“If” nêu điều kiện; “take that route” là chọn đường đó.
Còn nếu đi bộ, lối qua công viên ngắn hơn.|If you're walking, the path through the park is shorter.|“Shorter” là ngắn hơn; “through” chỉ đi qua.
Nhà ga nằm ở góc dưới bên phải bản đồ.|The station is in the bottom right corner of the map.|“Bottom right corner” là góc dưới bên phải.
Đường xanh dương dẫn đến nhà ga.|The blue line leads to the station.|“Leads to” nghĩa là dẫn tới điểm đến.
Biểu tượng xe buýt chỉ một trạm dừng.|The bus symbol marks a stop.|“Marks” là đánh dấu; “bus symbol” là biểu tượng xe buýt.
Trạm gần nhất ở đối diện hiệu thuốc.|The nearest stop is opposite the pharmacy.|“Nearest” là gần nhất; “opposite” là đối diện.
Bạn có thể dùng bản đồ này mà không cần mạng.|You can use this map without internet access.|“Without” nghĩa là không cần; “internet access” là kết nối mạng.
Hãy khoanh tròn điểm đến trước khi đi.|Circle your destination before you leave.|“Circle” là khoanh tròn; “before” chỉ thứ tự.
''',
    "a2-06-07": '''
Để tôi nhắc lại đường đi xem đúng chưa.|Let me repeat the directions to check I understood.|“Repeat the directions” là nhắc lại chỉ dẫn; “to check” nêu mục đích.
Trước tiên tôi đi thẳng đến đèn giao thông.|First, I go straight to the traffic lights.|“First” là bước đầu; “go straight” là đi thẳng.
Sau đó tôi rẽ trái, đúng không?|Then I turn left, right?|“Then” nêu bước sau; “right?” hỏi xác nhận.
Đúng, hãy rẽ trái ở đèn giao thông.|Yes, turn left at the traffic lights.|“At” xác định vị trí rẽ.
Tôi có cần đi qua ngân hàng không?|Do I need to go past the bank?|“Go past” là đi qua; “need to” hỏi có cần.
Có, ngân hàng sẽ ở bên phải bạn.|Yes, the bank will be on your right.|“On your right” là bên phải người đi.
Sau ngân hàng tôi rẽ phải ngay à?|Do I turn right immediately after the bank?|“Immediately after” nghĩa là ngay sau mốc.
Chưa, hãy đi thẳng thêm một dãy nhà.|Not yet. Go straight for one more block.|“Not yet” là chưa; “one more block” là thêm một dãy.
À, tôi rẽ ở cửa hàng sách phải không?|Oh, I turn at the bookshop, don't I?|Đuôi hỏi “don't I?” dùng để xác nhận điều mình nghĩ.
Đúng rồi, hãy rẽ phải tại cửa hàng sách.|That's right. Turn right at the bookshop.|“That's right” là xác nhận; “at” chỉ mốc rẽ.
Như vậy tôi sẽ thấy bưu điện trước mặt.|So I'll see the post office ahead of me.|“So” nêu kết quả; “ahead of me” là phía trước.
Bạn nói đúng, bưu điện ở cuối phố.|Exactly, the post office is at the end of the street.|“At the end of” là ở cuối phố.
Tôi đi bộ đến đó mất khoảng bao lâu?|About how long will it take me to walk there?|“How long will it take me” hỏi thời gian cá nhân cần.
Khoảng tám phút từ đây.|About eight minutes from here.|“From here” lấy vị trí hiện tại làm mốc.
Giờ tôi đã hiểu chỗ cần rẽ.|I understand where I need to turn now.|“Where I need to turn” là nơi cần rẽ.
Bạn có thể chỉ lại chỗ cửa hàng sách trên bản đồ không?|Could you show me the bookshop on the map again?|“Could you” nhờ lịch sự; “again” là lại.
Đây, cửa hàng sách nằm đối diện tiệm bánh.|Here it is. The bookshop is opposite the bakery.|“Opposite” là đối diện; “here it is” dùng khi chỉ vị trí.
Tôi sẽ tìm tiệm bánh để khỏi đi quá.|I'll look for the bakery so I don't go too far.|“So” nêu mục đích; “too far” là quá xa.
Tôi sẽ dùng tiệm bánh làm mốc để nhận ra chỗ rẽ.|I'll use the bakery as a landmark for the turn.|“As a landmark” là làm mốc; “for the turn” là cho chỗ rẽ.
Đúng, giờ bạn đã nắm đúng đường rồi.|Yes, you've got the directions right now.|“Got ... right” nghĩa là hiểu đúng; “directions” là chỉ đường.
''',
    "a2-06-08": '''
Xin lỗi, tôi nghĩ mình bị lạc.|Excuse me, I think I'm lost.|“I'm lost” nghĩa là bị lạc; “excuse me” mở lời lịch sự.
Tôi đang cố tìm nhà ga.|I'm trying to find the train station.|“Trying to find” là đang cố tìm; “station” là ga.
Bạn đang đứng gần địa điểm nào?|What place are you near now?|“Near” hỏi mốc xung quanh vị trí hiện tại.
Tôi đứng trước một cửa hàng có biển xanh.|I'm in front of a shop with a blue sign.|“In front of” là trước mặt; “with” mô tả biển hiệu.
Bạn có nhìn thấy bưu điện bên kia đường không?|Can you see the post office across the street?|“Across the street” là bên kia đường.
Có, tôi thấy tòa nhà màu vàng.|Yes, I can see the yellow building.|“Can see” là nhìn thấy; “yellow building” là tòa nhà vàng.
Vậy bạn đang ở đường Hoa.|Then you're on Hoa Street.|“Then” rút ra kết luận; “on” đi với tên đường.
Bạn đã đi quá chỗ rẽ đến nhà ga.|You've gone past the turn to the station.|“Gone past” là đã đi quá; “turn” là ngã rẽ.
Tôi cần quay lại bao xa?|How far do I need to go back?|“How far” hỏi quãng phải quay lại; “go back” là trở lại.
Hãy đi ngược lại khoảng một trăm mét.|Go back about one hundred meters.|“About” là khoảng; “meters” là mét.
Bạn sẽ thấy một ngã tư có đèn giao thông.|You'll see an intersection with traffic lights.|“With” mô tả ngã tư có đèn; “intersection” là ngã tư.
Ở đó rẽ trái và đi thẳng.|Turn left there and go straight.|“There” chỉ tại ngã tư vừa nói; hai động từ là hai bước.
Nhà ga nằm sau siêu thị.|The station is behind the supermarket.|“Behind” nghĩa là phía sau.
Siêu thị sẽ ở bên nào?|Which side will the supermarket be on?|“Which side” hỏi siêu thị ở bên trái hay bên phải.
Sau khi rẽ, siêu thị sẽ ở bên phải.|After you turn, the supermarket will be on your right.|“After you turn” chỉ thứ tự; “on your right” là bên phải.
Bạn có thể gửi vị trí của mình cho tôi không?|Can you send me your location?|“Send me your location” là gửi vị trí hiện tại.
Được, tôi sẽ gửi ghim vị trí qua điện thoại.|Sure, I'll send you a location pin on my phone.|“Location pin” là ghim vị trí trên bản đồ.
Tôi sẽ kiểm tra bản đồ và đi theo đường bạn nói.|I'll check the map and follow your directions.|“Follow your directions” là làm theo chỉ đường.
Nếu vẫn không thấy ga, tôi sẽ gọi lại.|If I still can't find the station, I'll call again.|“If” nêu tình huống; “call again” là gọi lại.
Cảm ơn, giờ tôi biết mình đang ở đâu.|Thanks, now I know where I am.|“Where I am” là vị trí của tôi trong câu gián tiếp.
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
