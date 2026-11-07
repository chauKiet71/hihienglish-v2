import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-03-12": '''
Hãy đọc cách Mai và Tuấn lên kế hoạch đi chơi.|Read how Mai and Tuan plan their outing.|“Plan their outing” là lên kế hoạch đi chơi; “how” hỏi cách làm.
Mai muốn đi sở thú vào sáng Chủ nhật.|Mai wants to visit the zoo on Sunday morning.|“Wants to” diễn tả mong muốn; “on” đi với buổi của ngày.
Tuấn thích đi thủy cung hơn.|Tuan would rather go to the aquarium.|“Would rather” nghĩa là thích lựa chọn này hơn.
Hai nơi đều ở trong thành phố.|Both places are in the city.|“Both” chỉ hai nơi; “in the city” là trong thành phố.
Sở thú xa nhà Tuấn hơn thủy cung.|The zoo is farther from Tuan's home than the aquarium is.|“Farther ... than” so sánh khoảng cách của hai nơi.
Thủy cung gần trạm tàu điện.|The aquarium is near the train station.|“Near” chỉ vị trí gần; “train station” là ga tàu.
Mai hỏi Tuấn có thích xem cá không.|Mai asks Tuan if he likes looking at fish.|“Asks ... if” dẫn câu hỏi có hoặc không.
Tuấn nói cậu ấy rất thích cá biển.|Tuan says he really likes sea fish.|“Really” nhấn mạnh mức độ thích; “sea fish” là cá biển.
Mai chưa đến thủy cung bao giờ.|Mai has never visited the aquarium.|“Has never visited” nói trải nghiệm chưa có đến hiện tại.
Vì vậy Mai đồng ý chọn thủy cung.|So Mai agrees to choose the aquarium.|“So” nêu kết quả; “agrees to” là đồng ý.
Thủy cung mở cửa lúc chín giờ.|The aquarium opens at nine.|Thì hiện tại diễn tả giờ mở cửa theo lịch.
Mai muốn đến đó ngay khi mở cửa.|Mai wants to arrive when it opens.|“When it opens” chỉ đúng lúc nơi đó mở cửa.
Tuấn phải giúp bố vào buổi sáng.|Tuan has to help his father in the morning.|“Has to” diễn tả việc phải làm.
Cậu ấy chỉ rảnh sau mười giờ.|He won't be free until after ten.|“Won't be free until” nghĩa là phải đến sau mười giờ mới rảnh.
Mai đề nghị gặp lúc mười giờ ba mươi.|Mai suggests meeting at ten thirty.|Sau “suggests” dùng động từ thêm “-ing”.
Tuấn nói giờ đó rất phù hợp.|Tuan says that time works well for him.|“Works well for him” nghĩa là phù hợp với cậu ấy.
Họ sẽ gặp tại cổng thủy cung.|They'll meet at the aquarium entrance.|“They'll meet” nói cuộc hẹn; “at” chỉ nơi gặp.
Mai sẽ đi xe buýt đến đó.|Mai will take the bus there.|“Take the bus” là đi xe buýt; “there” là đến đó.
Tuấn sẽ đi bộ vì nhà cậu ở gần.|Tuan will walk because he lives nearby.|“Because” nêu lý do; “nearby” là ở gần.
Hai bạn dự định ăn trưa sau khi tham quan.|They plan to have lunch after their visit.|“Plan to” nói dự định; “after” chỉ thứ tự.
''',
    "a2-03-13": '''
Chúng ta có bao nhiêu tiền cho chuyến đi?|How much money do we have for the trip?|“How much” hỏi lượng tiền; “for the trip” chỉ mục đích.
Mỗi người có khoảng một trăm nghìn đồng.|Each of us has about one hundred thousand dong.|“Each of us” là mỗi người; động từ theo số ít là “has”.
Vé vào vườn hoa là bao nhiêu?|How much is a ticket to the flower garden?|“How much is” hỏi giá; “ticket to” là vé vào.
Một vé giá ba mươi nghìn đồng.|One ticket costs thirty thousand dong.|“Costs” nêu giá của một vé.
Chúng ta sẽ đi xe buýt khứ hồi chứ?|Are we taking the bus both ways?|“Both ways” nghĩa là cả chiều đi và chiều về.
Có, tổng tiền xe là hai mươi nghìn đồng.|Yes, the bus will cost twenty thousand dong in total.|“In total” là tính tổng; “will cost” dự tính chi phí.
Vậy chúng ta còn năm mươi nghìn đồng mỗi người.|That leaves fifty thousand dong per person.|“Leaves” ở đây nghĩa là còn lại; “per person” là mỗi người.
Chúng ta có nên mua đồ ăn ở đó không?|Should we buy food there?|“Should we” hỏi ý kiến về kế hoạch.
Tôi nghĩ mang đồ ăn theo sẽ rẻ hơn.|I think bringing food will be cheaper.|“Bringing food” làm chủ ngữ; “cheaper” là rẻ hơn.
Tôi có thể làm cơm nắm ở nhà.|I can make rice balls at home.|“Rice balls” là cơm nắm; “at home” chỉ nơi làm.
Tôi sẽ mang một hộp trái cây.|I'll bring a box of fruit.|“A box of” chỉ hộp đựng trái cây.
Chúng ta cần bao nhiêu nước?|How much water do we need?|“How much” dùng với danh từ không đếm được như “water”.
Mỗi người nên mang một chai lớn.|Each person should bring a large bottle.|“Each person” là mỗi người; “should” là nên.
Tôi sẽ mang theo bình nước của mình.|I'll bring my own water bottle.|“My own” nhấn mạnh bình của bản thân.
Bạn nhớ mang mũ vì ngoài đó có nắng.|Remember to bring a hat because it will be sunny.|“Remember to” là nhớ; “because” nêu lý do.
Tôi cũng sẽ mang kem chống nắng.|I'll bring sunscreen too.|“Too” nghĩa là cũng; “sunscreen” là kem chống nắng.
Máy ảnh có cần thiết không?|Do we need a camera?|“Do we need” hỏi có cần; “camera” là máy ảnh.
Điện thoại của tôi chụp ảnh khá tốt.|My phone takes pretty good pictures.|“Takes pictures” là chụp ảnh; “pretty good” là khá tốt.
Vậy chúng ta không cần mang máy ảnh.|Then we don't need to bring a camera.|“Then” kết luận; “don't need to” là không cần.
Tôi sẽ kiểm tra lại đồ và tiền trước khi đi.|I'll check my bag and money before we leave.|“Before we leave” là trước lúc khởi hành.
''',
    "a2-03-14": '''
Chúng tôi định chơi bóng chuyền ở bãi biển Chủ nhật này.|We planned to play volleyball at the beach this Sunday.|“Planned to” là đã dự định; “at the beach” chỉ nơi.
Tôi đã rủ Hà và Nam đi cùng.|I invited Ha and Nam to join us.|“Invited ... to join us” là rủ họ đi cùng.
Cả hai đều nhận lời.|They both said yes.|“Both” chỉ cả hai; “said yes” là đồng ý.
Nhưng sáng thứ Bảy tôi xem dự báo thời tiết.|But on Saturday morning, I checked the weather forecast.|“But” nêu thay đổi; “checked” là đã xem.
Dự báo nói Chủ nhật sẽ mưa lớn.|The forecast said it would rain heavily on Sunday.|“Would rain” nói dự báo nhìn từ thứ Bảy; “heavily” là rất nhiều.
Tôi nhắn tin cho mọi người để đổi kế hoạch.|I messaged everyone to change our plan.|“To change” nêu mục đích nhắn tin.
Tôi đề nghị chơi bóng chuyền trong nhà.|I suggested playing indoor volleyball.|Sau “suggested” dùng động từ thêm “-ing”.
Hà nói nhà thi đấu đã kín chỗ.|Ha said the sports hall was fully booked.|“Fully booked” nghĩa là đã kín chỗ.
Nam đề xuất đến trung tâm trò chơi.|Nam suggested going to the games center.|“Suggested going” là đề xuất đi; “games center” là trung tâm trò chơi.
Ở đó có bàn bi lắc và nhiều trò khác.|There are foosball tables and other games there.|“There are” chỉ có nhiều thứ; “foosball” là bi lắc.
Tôi thấy đó là một ý tưởng hay.|I thought that was a good idea.|“Thought” là quá khứ của “think”; “good idea” là ý hay.
Chúng tôi quyết định gặp nhau lúc hai giờ chiều.|We decided to meet at two in the afternoon.|“Decided to” là đã quyết định; “at” chỉ giờ.
Trung tâm ở gần nhà của Hà.|The center is near Ha's home.|“Near” chỉ gần; “Ha's” chỉ sở hữu.
Hà hỏi có thể rủ em trai đi cùng không.|Ha asked if her younger brother could come too.|“Asked if” thuật lại câu hỏi; “too” là thêm nữa.
Chúng tôi đồng ý vì em ấy thích trò chơi.|We agreed because he likes games.|“Because” nêu lý do đồng ý; “likes” dùng với “he”.
Tôi gửi lại địa chỉ cho tất cả mọi người.|I sent the address to everyone again.|“Sent ... to” là gửi cho; “again” là lại.
Tôi nhắc họ không cần mang bóng.|I reminded them not to bring a ball.|“Reminded ... not to” là nhắc ai đừng làm gì.
Chúng tôi vẫn có thể vui dù trời mưa.|We can still have fun even if it rains.|“Even if” nghĩa là dù cho; “still” là vẫn.
Tôi mong được thử một trò chơi mới.|I'm looking forward to trying a new game.|Sau “look forward to” dùng động từ thêm “-ing”.
Khi trời đẹp, chúng tôi sẽ lại ra bãi biển.|When the weather is nice, we'll go to the beach another time.|“When” nêu điều kiện thời tiết; “another time” là lần khác.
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
