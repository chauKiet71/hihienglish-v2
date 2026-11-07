import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-09-12": '''
Hãy đọc cách nhóm bạn chọn món ở nhà hàng.|Read how the group chooses food at the restaurant.|“How” dẫn cách làm; “chooses food” là chọn món.
Nhóm có ba người: Mai, Sơn và Hòa.|There are three people in the group: Mai, Son, and Hoa.|“There are” giới thiệu số người; dấu hai chấm dẫn danh sách.
Mai muốn gọi một món súp.|Mai wants to order a soup.|“Wants to order” là muốn gọi món.
Cô ấy hỏi súp cà chua có sữa không.|She asks if the tomato soup contains milk.|“Asks if” dẫn câu hỏi có hoặc không; “contains” là có chứa.
Nhân viên nói súp có một ít kem sữa.|The server says it has a little cream.|“A little” chỉ lượng nhỏ; “cream” là kem sữa.
Mai chọn súp rau để chia cùng cả nhóm.|Mai chooses vegetable soup to share with the group.|“To share” nêu mục đích; “vegetable soup” là súp rau.
Sơn muốn cơm gà nhưng không ăn hành.|Son wants chicken rice, but he doesn't eat onions.|“But” nêu yêu cầu khác; “doesn't eat” là không ăn.
Nhân viên nói bếp có thể không cho hành.|The server says the kitchen can leave out the onions.|“Leave out” nghĩa là bỏ nguyên liệu khi nấu.
Hòa hỏi món mì có đậu phộng không.|Hoa asks if the noodles contain peanuts.|“Contain peanuts” là có chứa đậu phộng.
Nhân viên không chắc nên hỏi đầu bếp.|The server isn't sure, so she asks the chef.|“So” nêu kết quả; “isn't sure” là không chắc.
Đầu bếp nói món mì không dùng đậu phộng.|The chef says the noodles are made without peanuts.|“Without” nghĩa là không dùng thành phần đó.
Hòa gọi một phần mì xào rau.|Hoa orders stir-fried vegetable noodles.|“Orders” là gọi món; “stir-fried” là xào.
Mai gọi thêm một phần cơm cá.|Mai also orders fish with rice.|“Also” nghĩa là thêm; “with rice” là kèm cơm.
Vậy cả nhóm có ba món chính.|So the group has three main dishes.|“So” nêu kết quả; mỗi người một món chính.
Cả nhóm sẽ chia nhau bát súp rau.|The group will share the bowl of vegetable soup.|“Will share” nói cả nhóm sẽ ăn chung; “bowl of” là một bát.
Sơn muốn một ly trà nóng.|Son would like a cup of hot tea.|“Would like” là muốn một cách lịch sự.
Mai và Hòa chọn nước lọc.|Mai and Hoa choose water.|“Choose” là chọn; chủ ngữ hai người dùng động từ nguyên dạng.
Nhân viên đọc lại các món để kiểm tra.|The server repeats the order to check it.|“Repeats” là đọc lại; “to check” nêu mục đích.
Sơn nhắc rằng cơm gà không được có hành.|Son reminds her that the chicken rice needs no onions.|“Reminds her that” là nhắc nhân viên về yêu cầu.
Nhân viên ghi yêu cầu đó vào đơn.|The server writes that request on the order.|“Writes ... on” là ghi lên; “request” là yêu cầu.
''',
    "a2-09-13": '''
Tôi đã gọi mì rau nhưng muốn hỏi lại thành phần.|I ordered the vegetable noodles, but I'd like to check the ingredients.|“But” nêu điều muốn hỏi thêm; “ingredients” là nguyên liệu.
Bạn cần tránh loại thực phẩm nào?|Is there anything you need to avoid?|“Need to avoid” là cần tránh; “anything” dùng trong câu hỏi.
Tôi không ăn được tôm.|I can't eat shrimp.|“Can't eat” nêu giới hạn ăn uống; “shrimp” là tôm.
Món mì này có tôm không?|Does this noodle dish contain shrimp?|“Contain” hỏi một nguyên liệu có trong món không.
Tôi sẽ hỏi đầu bếp trước khi xác nhận.|I'll ask the chef before confirming.|“Before confirming” nghĩa là kiểm tra trước khi xác nhận.
Đầu bếp nói nước sốt có tôm khô.|The chef says the sauce contains dried shrimp.|“Contains” nghĩa là có chứa; “dried shrimp” là tôm khô.
Vậy tôi cần đổi sang món khác.|Then I need to change my order.|“Then” nêu kết quả; “change my order” là đổi món.
Tôi có thể chọn cơm rau không?|Could I have the vegetable rice instead?|“Instead” là thay thế; “could I” hỏi lịch sự.
Để tôi kiểm tra nguyên liệu món cơm.|Let me check the ingredients in the rice dish.|“Let me check” là để tôi kiểm tra; “ingredients” là nguyên liệu.
Món cơm không có tôm hoặc nước sốt tôm.|The rice dish has no shrimp or shrimp sauce.|“No ... or ...” nối hai thứ không có trong món.
Bếp có thể dùng chảo riêng để làm món đó không?|Could the kitchen use a separate pan for it?|“Separate pan” là chảo riêng; “could” hỏi khả năng.
Tôi sẽ hỏi bếp về cách chế biến.|I'll ask the kitchen how they prepare it.|“How they prepare it” là cách bếp chế biến món.
Nếu không chắc, xin đừng gọi món đó cho tôi.|If you're not sure, please don't add it to my order.|“If” nêu điều kiện; “add ... to my order” là thêm vào đơn.
Đầu bếp xác nhận có thể dùng chảo riêng.|The chef confirms that a separate pan is available.|“Confirms that” là xác nhận; “available” là có thể dùng.
Cảm ơn, tôi sẽ đổi sang cơm rau.|Thanks, I'll change my order to vegetable rice.|“Change ... to” nghĩa là đổi sang món khác.
Món mì đã được nấu chưa?|Have the noodles been cooked yet?|“Yet” hỏi việc đã xảy ra đến giờ chưa.
Chưa, chúng tôi có thể sửa đơn ngay.|Not yet. We can change the order now.|“Not yet” là chưa; “now” là ngay.
Xin nhắc lại món mới của tôi.|Could you repeat my new order?|“Could you” nhờ lịch sự; “new order” là món mới.
Một phần cơm rau, dùng chảo riêng.|One vegetable rice dish, made in a separate pan.|“Made in a separate pan” nhắc lại điều kiện chế biến.
Đúng rồi, cảm ơn vì đã kiểm tra kỹ.|That's right. Thank you for checking carefully.|Sau “thank you for” dùng động từ thêm “-ing”.
''',
    "a2-09-14": '''
Tối qua tôi ăn tối cùng ba người bạn.|Last night, I had dinner with three friends.|“Had dinner” là đã ăn tối; “with” chỉ người cùng ăn.
Lúc bảy giờ, chúng tôi gọi cá, hai phần mì và một phần cơm rau.|At seven, we ordered fish, two noodle dishes, and vegetable rice.|“At seven” chỉ giờ gọi; bốn món chính dành cho bốn người.
Sau hai mươi phút, chúng tôi vẫn chưa có món.|After twenty minutes, we still didn't have our food.|“Still didn't have” nhấn mạnh tiếp tục phải chờ.
Tôi gọi nhân viên đến bàn để hỏi.|I called the server over to our table to ask.|“Called ... over” là gọi người đến gần; “to ask” nêu mục đích.
Tôi hỏi món của chúng tôi còn bao lâu.|I asked how much longer our food would take.|“How much longer” hỏi còn bao lâu nữa.
Nhân viên xin lỗi và đi kiểm tra bếp.|The server apologized and went to check with the kitchen.|“Apologized” là xin lỗi; “check with” là hỏi xác nhận.
Món cá cần thêm khoảng năm phút.|The fish needed about five more minutes.|“Five more minutes” là thêm khoảng năm phút.
Món mì của hai bạn tôi đã làm xong.|My two friends' noodle dishes were ready.|“Friends'” chỉ sở hữu số nhiều; “were ready” là đã xong.
Chúng tôi muốn nhận món cùng một lúc.|We wanted all the food to come out together.|“Come out together” là được mang ra cùng lúc.
Nhân viên nói sẽ mang tất cả ra khi cá xong.|The server said she'd bring everything out when the fish was ready.|“When” chỉ mốc thời gian; “everything” là tất cả món.
Trong lúc chờ, cả nhóm uống hết nước trong bình.|While we waited, we finished the water in the jug.|“While” chỉ lúc chờ; “finished the water” là uống hết nước.
Tôi xin thêm nước cho cả nhóm.|I asked for more water for the group.|“Asked for” là xin; “more water” là thêm nước.
Nhân viên mang bình mới và bốn chiếc cốc.|The server brought a fresh jug and four glasses.|“Brought” là đã mang; “four glasses” là bốn cốc.
Một người bạn muốn nước không có đá.|One friend wanted water without ice.|“Without ice” nghĩa là không có đá.
Nhân viên rót nước thường cho bạn ấy.|The server poured room-temperature water for her.|“Poured” là rót; “room-temperature” là nước thường.
Cuối cùng tất cả món ăn đều được mang ra.|At last, all the dishes were brought out.|“At last” là cuối cùng; “were brought out” là được mang ra.
Nhân viên hỏi chúng tôi có cần gì thêm không.|The server asked if we needed anything else.|“Asked if” dẫn câu hỏi có hoặc không; “anything else” là gì thêm.
Chúng tôi nói hiện giờ đã đủ.|We said we had everything we needed.|“Everything we needed” là mọi thứ cần thiết.
Món ăn còn nóng và chúng tôi bắt đầu ăn.|The food was still hot, and we started eating.|“Still hot” là vẫn nóng; “started eating” là bắt đầu ăn.
Trước khi về, tôi cảm ơn nhân viên đã hỗ trợ.|Before leaving, I thanked the server for her help.|Sau “thanked ... for” dùng danh từ chỉ lý do cảm ơn.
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
