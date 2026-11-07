import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-09-06": '''
Xin lỗi, tôi muốn đổi món vừa gọi.|Excuse me, I'd like to change my order.|“I'd like to” là yêu cầu lịch sự; “change my order” là đổi món.
Bạn đã gọi món cơm cá phải không?|You ordered the fish and rice, right?|“Right?” xin xác nhận; “ordered” là đã gọi.
Đúng, nhưng tôi muốn ăn món nhẹ hơn.|Yes, but I'd prefer something lighter.|“But” nêu thay đổi; “lighter” là nhẹ bụng hơn.
Bếp đã bắt đầu làm món đó chưa?|Has the kitchen started preparing it?|“Has ... started” hỏi việc đã bắt đầu chưa; “it” thay cho món.
Để tôi kiểm tra cho bạn.|Let me check for you.|“Let me check” nghĩa là để tôi kiểm tra.
Đầu bếp chưa bắt đầu nấu.|The chef hasn't started cooking yet.|“Hasn't ... yet” nghĩa là đến giờ vẫn chưa.
Tôi có thể đổi sang súp rau không?|Could I change it to vegetable soup?|“Could I” hỏi lịch sự; “change it to” là đổi thành.
Được, tôi sẽ sửa đơn gọi món.|Yes, I'll change your order.|“I'll change” là sẽ sửa; “order” là đơn gọi món.
Món súp có bánh mì ăn kèm không?|Does the soup come with bread?|“Come with” hỏi món có kèm theo gì.
Có, món đó có một lát bánh mì.|Yes, it comes with a slice of bread.|“A slice of” chỉ một lát; “comes with” là kèm.
Tôi cũng muốn đổi đồ uống.|I'd like to change my drink too.|“Too” là cũng; “drink” là đồ uống.
Tôi đã gọi trà đá nhưng muốn nước chanh.|I ordered iced tea, but I'd like lemonade.|“But” nối đồ uống cũ và lựa chọn mới.
Ly trà đá đã sẵn sàng chưa?|Is the iced tea ready yet?|“Ready yet” hỏi đồ uống đã chuẩn bị xong chưa.
Chưa, chúng tôi có thể đổi được.|Not yet. We can change it.|“Not yet” là chưa; “can change” là có thể đổi.
Nước chanh đắt hơn trà đá không?|Is lemonade more expensive than iced tea?|“More expensive than” so sánh giá hai đồ uống.
Đúng, nước chanh đắt hơn mười nghìn đồng.|Yes, lemonade costs ten thousand dong more.|“Costs ... more” nêu mức chênh giá.
Tôi đồng ý với khoản chênh đó.|That's fine with me.|“That's fine with me” nghĩa là tôi đồng ý.
Xin nhắc lại đơn mới giúp tôi.|Could you repeat my new order, please?|“Could you” nhờ lịch sự; “new order” là đơn sau đổi.
Một súp rau và một nước chanh.|One vegetable soup and one lemonade.|Hai món được liệt kê trong lời xác nhận đơn.
Đúng rồi, cảm ơn bạn đã giúp đổi món.|That's right. Thanks for changing it for me.|“Thanks for” theo sau bởi động từ thêm “-ing”.
''',
    "a2-09-07": '''
Xin lỗi, chúng tôi gọi món khá lâu rồi mà vẫn chưa thấy món.|Excuse me, we ordered a while ago, but our food isn't here yet.|“A while ago” là khá lâu trước đó; “yet” là vẫn chưa.
Bạn có thể kiểm tra đơn của chúng tôi không?|Could you check our order, please?|“Could you” nhờ lịch sự; “order” là đơn gọi món.
Chúng tôi gọi món lúc mười hai giờ mười.|We ordered at twelve ten.|“Ordered” là đã gọi; “at” chỉ giờ.
Bây giờ đã gần mười hai giờ bốn mươi.|It's almost twelve forty now.|“Almost” nghĩa là gần đến; “now” là hiện tại.
Món cơm gà của tôi đã làm xong chưa?|Is my chicken rice ready yet?|“Ready yet” hỏi đã sẵn sàng chưa.
Tôi sẽ hỏi bếp ngay.|I'll ask the kitchen right away.|“Right away” là ngay; “ask the kitchen” là hỏi bếp.
Đầu bếp nói món sẽ xong sau năm phút nữa.|The chef says it'll be ready in five minutes.|“In five minutes” nghĩa là năm phút nữa.
Bạn của tôi cũng đang chờ món mì.|My friend is waiting for her noodles too.|“Waiting for” là đang đợi; “too” là cũng.
Hai món có thể được mang ra cùng lúc không?|Can both dishes be served together?|“Both dishes” là cả hai món; “together” là cùng lúc.
Tôi sẽ nhờ bếp mang ra cùng nhau.|I'll ask the kitchen to bring them out together.|“Ask ... to” là nhờ; “bring ... out” là mang món ra.
Chúng tôi có chuyến xe lúc một giờ mười lăm.|We have a bus to catch at one fifteen.|“A bus to catch” là chuyến xe cần kịp.
Vậy chúng tôi cần ăn khá nhanh.|So we need to eat fairly quickly.|“So” nêu kết quả; “fairly quickly” là khá nhanh.
Tôi xin lỗi vì món đến chậm.|I'm sorry your food is taking so long.|“Taking so long” nghĩa là mất nhiều thời gian.
Cảm ơn bạn đã kiểm tra giúp.|Thank you for checking for us.|Sau “thank you for” dùng động từ thêm “-ing”.
Đây là hai món của các bạn.|Here are your two dishes.|“Here are” dùng với hai món số nhiều.
Cơm gà này là của tôi.|This chicken rice is mine.|“Mine” nghĩa là của tôi, không cần danh từ sau.
Món mì là của bạn tôi.|The noodles are my friend's.|“Friend's” chỉ sở hữu; “noodles” dùng “are”.
Món ăn vẫn còn nóng.|The food is still hot.|“Still” nghĩa là vẫn; “hot” là nóng.
Chúng tôi vẫn kịp chuyến xe.|We still have time to catch the bus.|“Still have time to” là vẫn đủ thời gian để.
Lần sau tôi sẽ hỏi trước món mất bao lâu.|Next time, I'll ask how long the food will take.|“How long ... will take” hỏi thời gian chuẩn bị món.
''',
    "a2-09-08": '''
Xin lỗi, bạn có thể cho tôi thêm nước không?|Excuse me, could I have some more water?|“Could I have” là yêu cầu lịch sự; “some more” là thêm.
Tất nhiên, tôi sẽ mang một bình nước.|Of course. I'll bring a jug of water.|“A jug of” là một bình; “I'll bring” là sẽ mang.
Tôi có thể xin thêm hai chiếc cốc không?|Could I have two more glasses?|“Two more” là thêm hai; “glasses” là những chiếc cốc.
Chúng tôi có thêm hai người bạn vừa đến.|Two more friends just arrived.|“Two more friends” là thêm hai bạn; “just arrived” là vừa đến.
Tôi sẽ mang cốc ra ngay.|I'll bring the glasses right away.|“Right away” nghĩa là ngay lập tức.
Bạn muốn nước lạnh hay nước thường?|Would you like cold water or room-temperature water?|“Or” nêu hai lựa chọn; “room-temperature” là nước nhiệt độ phòng.
Cho chúng tôi nước thường.|Room-temperature water, please.|“Please” làm lời yêu cầu lịch sự.
Tôi có thể xin một ít đá để riêng không?|Could I have some ice on the side?|“On the side” là để riêng; “some ice” là một ít đá.
Được, tôi sẽ mang đá trong một chiếc bát nhỏ.|Sure, I'll bring the ice in a small bowl.|“In a small bowl” chỉ đồ đựng đá.
Bình nước này đã hết rồi.|This jug of water is empty.|“Empty” nghĩa là đã hết, không còn nước.
Bạn có thể rót thêm giúp không?|Could you refill it, please?|“Refill” là rót đầy lại; “please” tăng lịch sự.
Tôi sẽ lấy thêm nước từ quầy.|I'll get more water from the counter.|“From the counter” chỉ nơi lấy nước.
Nước lọc có tính thêm tiền không?|Is there an extra charge for water?|“Extra charge” là khoản tính thêm; “for water” chỉ món.
Nước lọc ở đây miễn phí.|Plain water is free here.|“Plain water” là nước lọc; “free” là miễn phí.
Tôi muốn gọi thêm một chai nước có ga.|I'd like to order a bottle of sparkling water too.|“Sparkling water” là nước có ga; “too” là thêm.
Chai nước có ga có trong thực đơn đồ uống.|Sparkling water is on the drinks menu.|“On the menu” là có ghi trong thực đơn.
Bạn có thể mang chai còn đóng nắp ra không?|Could you bring the bottle unopened?|“Unopened” nghĩa là còn nguyên nắp, chưa mở.
Được, tôi sẽ mang nguyên chai đến bàn.|Yes, I'll bring it to the table unopened.|“Unopened” mô tả tình trạng chai khi mang ra.
Cảm ơn, giờ cả nhóm đều có đủ nước.|Thanks, everyone has enough water now.|“Enough water” là đủ nước; “everyone” dùng động từ số ít.
Nếu cần thêm, chúng tôi sẽ gọi bạn.|If we need more, we'll let you know.|“If” nêu điều kiện; “let you know” là báo cho bạn.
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
