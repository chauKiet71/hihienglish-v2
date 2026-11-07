import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-08-15": '''
Tối đầu tiên ở khách sạn, vòi sen không có nước nóng.|On my first night at the hotel, the shower had no hot water.|“Had no hot water” mô tả sự cố; “first night” là đêm đầu.
Tôi gọi quầy lễ tân để báo vấn đề.|I called the front desk to report the problem.|“To report” nêu mục đích gọi; “front desk” là lễ tân.
Tôi nói mình ở phòng hai trăm linh sáu.|I said I was in room two oh six.|Số phòng 206 thường đọc “two oh six”.
Nhân viên hỏi nước có ấm lên sau vài phút không.|The clerk asked if the water got warm after a few minutes.|“Asked if” dẫn câu hỏi có hoặc không.
Tôi đã thử nhưng nước vẫn lạnh.|I tried, but the water stayed cold.|“But” nêu kết quả trái mong đợi; “stayed cold” là vẫn lạnh.
Nhân viên xin lỗi và cử người đến kiểm tra.|The clerk apologized and sent someone to check it.|“Sent someone to” là cử người làm việc gì.
Người đó nói thiết bị cần sửa.|The worker said the heater needed repairs.|“Needed repairs” nghĩa là cần sửa; “heater” là máy nước nóng.
Khách sạn đề nghị đổi cho tôi một phòng khác.|The hotel offered me another room.|“Offered me” nghĩa là đề nghị cho tôi; “another room” là phòng khác.
Phòng mới ở cùng tầng và có nước nóng.|The new room was on the same floor and had hot water.|“Same floor” là cùng tầng; “had” nêu tiện nghi.
Tôi chuyển hành lý sang phòng mới.|I moved my luggage to the new room.|“Moved ... to” là chuyển sang; “luggage” là hành lý.
Sáng trả phòng, tôi kiểm tra hóa đơn.|On check-out morning, I checked the bill.|“Check-out morning” là sáng trả phòng; “checked” là đã xem.
Hóa đơn ghi thêm một khoản phí đổi phòng.|The bill showed an extra charge for changing rooms.|“Extra charge” là khoản phí thêm; “for” nêu lý do ghi.
Tôi hỏi vì sao mình phải trả khoản đó.|I asked why I had to pay that charge.|“Asked why” dẫn câu hỏi về lý do; “had to” là phải.
Nhân viên kiểm tra lại thông tin đặt phòng.|The clerk checked the booking details again.|“Again” là lại; “booking details” là thông tin đặt phòng.
Nhân viên nói đó là một lỗi.|The clerk said it was a mistake.|“Mistake” là sai sót; “said” dẫn lời giải thích.
Họ xóa khoản phí đó khỏi hóa đơn.|They removed the charge from the bill.|“Removed ... from” là bỏ khỏi.
Tổng tiền chỉ còn tiền phòng và bữa sáng.|The total now included only the room and breakfast.|“Only” nhấn mạnh chỉ còn hai khoản.
Tôi thanh toán bằng thẻ và nhận biên lai.|I paid by card and got a receipt.|“Paid by card” là đã trả bằng thẻ; “receipt” là biên lai.
Tôi cảm ơn nhân viên đã sửa hóa đơn.|I thanked the clerk for correcting the bill.|Sau “thanked ... for” dùng động từ thêm “-ing”.
Sau đó tôi trả thẻ phòng và rời khách sạn.|Then I returned the room key card and left the hotel.|“Then” chỉ việc tiếp theo; “returned” là trả lại.
''',
    "a2-09-01": '''
Tôi xem thực đơn trước khi gọi món.|I read the menu before ordering.|“Before ordering” là trước khi gọi món; “menu” là thực đơn.
Trang đầu có các món khai vị.|The first page lists the starters.|“Lists” nghĩa là liệt kê; “starters” là món khai vị.
Món súp rau nằm ở đầu danh sách.|Vegetable soup is at the top of the list.|“At the top of” là ở đầu danh sách.
Súp giá bốn mươi nghìn đồng một bát.|The soup costs forty thousand dong per bowl.|“Costs” nêu giá; “per bowl” là mỗi bát.
Phần món chính có cơm, mì và cá.|The main course section has rice, noodles, and fish.|“Main course section” là phần món chính.
Món cơm gà được phục vụ với rau.|The chicken rice comes with vegetables.|“Comes with” trong thực đơn nghĩa là có kèm.
Tôi muốn biết món đó có cay không.|I want to know if that dish is spicy.|“If” dẫn câu hỏi có hoặc không; “spicy” là cay.
Thực đơn ghi món này không cay.|The menu says this dish is not spicy.|“Says” dùng cho thông tin ghi trên thực đơn.
Có một biểu tượng chiếc lá bên cạnh món chay.|A leaf symbol appears next to vegetarian dishes.|“Next to” là bên cạnh; “vegetarian dishes” là món chay.
Món đậu phụ có biểu tượng đó.|The tofu dish has that symbol.|“That symbol” thay cho biểu tượng lá vừa nói.
Tôi tìm phần đồ uống ở cuối thực đơn.|I find the drinks section at the end of the menu.|“At the end of” là ở cuối; “drinks section” là phần đồ uống.
Nước cam giá ba mươi nghìn đồng.|Orange juice costs thirty thousand dong.|“Costs” nêu giá; đồ uống làm chủ ngữ số ít.
Trà nóng rẻ hơn nước cam.|Hot tea is cheaper than orange juice.|“Cheaper than” so sánh giá hai đồ uống.
Tôi cũng xem phần tráng miệng.|I also look at the desserts section.|“Also” là cũng; “desserts” là món tráng miệng.
Có chè trái cây và bánh sô-cô-la.|The menu has fruit chè and chocolate cake.|“Has” dùng để nói thực đơn có hai món; “chè” là món tráng miệng Việt Nam.
Giá được ghi bên phải tên món.|Prices are shown to the right of each dish name.|“To the right of” chỉ vị trí của giá trên thực đơn.
Tôi nên kiểm tra giá trước khi chọn.|I should check the price before choosing.|“Should” là nên; “before choosing” chỉ thứ tự.
Thực đơn có ghi nguyên liệu của từng món.|The menu lists the ingredients for each dish.|“Ingredients” là nguyên liệu; “lists” là liệt kê.
Tôi có thể hỏi nhân viên nếu không hiểu một từ.|I can ask the server if I don't understand a word.|“If” nêu trường hợp; “server” là nhân viên phục vụ.
Sau khi đọc xong, tôi chọn súp và cơm gà.|After reading, I choose the soup and chicken rice.|“After reading” chỉ thứ tự; “choose” là chọn.
''',
    "a2-09-02": '''
Hôm nay nhà hàng có món đặc biệt nào không?|Do you have any specials today?|“Specials” là các món đặc biệt trong ngày.
Hôm nay chúng tôi có cá nướng với rau.|Today we have grilled fish with vegetables.|“Grilled fish” là cá nướng; “with” chỉ món ăn kèm.
Món đó khác món cá trong thực đơn thế nào?|How is it different from the fish on the menu?|“Different from” hỏi điểm khác giữa hai món.
Cá hôm nay được nướng với chanh và rau thơm.|Today's fish is grilled with lemon and herbs.|“Is grilled with” nêu cách chế biến và nguyên liệu.
Món đặc biệt có kèm cơm không?|Does the special come with rice?|“Come with” hỏi món có ăn kèm gì.
Có, món này có một bát cơm nhỏ.|Yes, it comes with a small bowl of rice.|“Comes with” là được phục vụ kèm.
Món đó giá bao nhiêu?|How much is that special?|“How much” hỏi giá món.
Nó giá một trăm hai mươi nghìn đồng.|It's one hundred and twenty thousand dong.|“It's” nối món với giá tiền.
Có món đặc biệt không có thịt không?|Is there a meat-free special?|“Meat-free” nghĩa là không có thịt; “is there” hỏi có.
Có, chúng tôi có mì xào nấm.|Yes, we have stir-fried noodles with mushrooms.|“Stir-fried noodles” là mì xào; “with mushrooms” là có nấm.
Mì xào nấm có cay không?|Are the mushroom noodles spicy?|“Are” đi với “noodles” số nhiều; “spicy” là cay.
Không, nhưng bạn có thể thêm ớt.|No, but you can add chili.|“But” nêu lựa chọn thêm; “add” là thêm vào.
Món đó có phục vụ vào bữa tối không?|Is that dish available for dinner?|“Available for dinner” là có phục vụ vào bữa tối.
Có, chúng tôi phục vụ món này cả ngày.|Yes, we serve it all day.|“All day” nghĩa là cả ngày; “serve” là phục vụ.
Món đặc biệt còn trong bao lâu?|How long is the special available?|“How long” hỏi khoảng thời gian còn phục vụ.
Chỉ đến hết ngày hôm nay.|Only until the end of today.|“Until” nêu mốc kết thúc; “only” nhấn mạnh.
Bạn muốn gọi món cá hay món mì?|Would you like the fish or the noodles?|“Would you like” hỏi lựa chọn lịch sự; “or” nối hai món.
Tôi sẽ chọn mì xào nấm.|I'll have the mushroom noodles.|“I'll have” là cách gọi món tự nhiên.
Bạn muốn thêm nước uống không?|Would you like a drink with that?|“With that” là dùng cùng món vừa gọi.
Cho tôi một cốc nước lọc.|A glass of water, please.|“A glass of” là một cốc; “please” làm yêu cầu lịch sự.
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
