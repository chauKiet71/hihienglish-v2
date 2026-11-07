import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-03-06": '''
Ngày mai chúng ta sẽ đi dã ngoại bên sông.|Tomorrow we're going to have a picnic by the river.|“Be going to” nói kế hoạch; “by the river” là bên sông.
Tôi cần chuẩn bị những gì?|What do I need to prepare?|“Need to” hỏi việc cần làm; “prepare” là chuẩn bị.
Hãy bắt đầu bằng danh sách đồ cần mang.|Let's start with a packing list.|“Let's” đề nghị cùng làm; “packing list” là danh sách đồ cần mang.
Chúng ta nên mang một tấm khăn lớn.|We should bring a large blanket.|“Should” đưa ra đề xuất; “bring” là mang theo.
Tôi sẽ mang khăn vì nhà tôi có sẵn.|I'll bring the blanket because I already have one.|“Because” nêu lý do; “already” là đã có sẵn.
Bạn có thể chuẩn bị bánh mì kẹp không?|Can you prepare the sandwiches?|“Can you” hỏi khả năng nhận việc; “prepare” là chuẩn bị.
Được, tôi sẽ làm bốn chiếc.|Sure, I'll make four.|“I'll” nói việc sẽ làm; “four” thay cho bốn chiếc bánh.
Chúng ta cũng cần đủ nước uống.|We also need enough drinking water.|“Enough” nghĩa là đủ; “drinking water” là nước uống.
Tôi có hai chai nước lớn.|I have two large bottles of water.|“Bottles of” là đơn vị đếm của nước.
Mỗi người hãy mang theo cốc riêng.|Everyone should bring their own cup.|“Their own” chỉ cốc của mỗi người.
Tôi sẽ bỏ thêm trái cây vào túi.|I'll put some fruit in the bag too.|“Put ... in” là bỏ vào; “too” là thêm nữa.
Chúng ta cần dao để cắt trái cây không?|Do we need a knife to cut the fruit?|“To cut” nêu mục đích dùng dao.
Không cần, tôi sẽ cắt sẵn ở nhà.|No, I'll cut it at home first.|“At home first” nghĩa là cắt sẵn ở nhà trước.
Nhớ mang mũ nếu trời nắng.|Remember to bring a hat if it's sunny.|“Remember to” là nhớ làm; “if” nêu điều kiện.
Tôi cũng sẽ dùng kem chống nắng.|I'll use sunscreen as well.|“As well” nghĩa là cũng; “sunscreen” là kem chống nắng.
Tôi sẽ kiểm tra dự báo thời tiết tối nay.|I'll check the weather forecast tonight.|“I'll check” nói dự định; “tonight” là tối nay.
Chúng ta nên mang túi đựng rác.|We should bring a bag for our rubbish.|“For our rubbish” nêu mục đích của túi.
Tôi muốn để nơi đó sạch khi ra về.|I want to leave the place clean when we go.|“Leave ... clean” là giữ nơi đó sạch lúc rời đi.
Tôi sẽ kiểm tra lại túi trước khi ngủ.|I'll check my bag again before bed.|“Again” là lại; “before bed” là trước khi ngủ.
Danh sách này giúp chúng ta không quên đồ.|This list helps us avoid forgetting anything.|“Helps us avoid” là giúp tránh; “anything” chỉ bất cứ món đồ nào.
''',
    "a2-03-07": '''
Chúng ta đã định đi dã ngoại vào Chủ nhật.|We planned to have a picnic on Sunday.|“Planned to” là đã lên kế hoạch; “on” đi với ngày.
Nhưng dự báo nói trời sẽ mưa cả ngày.|But the forecast says it will rain all day.|“But” nêu trở ngại; “all day” là cả ngày.
Chúng ta nên thay đổi kế hoạch.|We should change our plan.|“Should” đưa ra đề xuất; “change our plan” là đổi kế hoạch.
Hay là đi xem phim trong nhà?|How about going to the cinema instead?|“How about” dùng để gợi ý; “instead” là thay vào đó.
Tôi đã xem bộ phim mới đó rồi.|I've already seen that new movie.|“Already” là đã rồi; “have seen” nói kinh nghiệm đến hiện tại.
Vậy chúng ta có thể đến bảo tàng.|Then we could visit the museum.|“Then” nối phương án mới; “could” gợi ý khả năng.
Bảo tàng ở gần trạm xe buýt.|The museum is close to the bus stop.|“Close to” nghĩa là gần; “bus stop” là trạm xe.
Chúng ta vẫn có thể dùng vé xe đã mua.|We can still use the bus tickets we bought.|“Still” nghĩa là vẫn; “we bought” bổ nghĩa cho vé.
Bạn nghĩ bảo tàng có đông vào ngày mưa không?|Do you think the museum will be crowded on a rainy day?|“Will be” dự đoán; “crowded” là đông người.
Có thể đông, nên chúng ta hãy đến sớm.|It might be crowded, so let's go early.|“Might” chỉ khả năng; “so” nêu kết quả.
Tôi sẽ kiểm tra giờ mở cửa trên trang web.|I'll check the opening hours on the website.|“Opening hours” là giờ mở cửa; “on the website” chỉ nguồn.
Nó mở cửa lúc chín giờ sáng Chủ nhật.|It opens at nine on Sunday morning.|Thì hiện tại diễn tả lịch mở cửa cố định.
Chúng ta gặp nhau ở trạm lúc tám giờ rưỡi nhé?|Shall we meet at the stop at half past eight?|“Shall we” đề nghị; “half past eight” là tám giờ rưỡi.
Tôi sẽ nhắn cho mọi người về thay đổi này.|I'll message everyone about this change.|“Message ... about” là nhắn cho ai về một việc.
Tôi nên làm gì với đồ ăn đã chuẩn bị?|What should I do with the food I prepared?|“What should I do with” hỏi cách xử lý đồ đã có.
Chúng ta có thể ăn sau khi tham quan.|We can eat it after the visit.|“After the visit” chỉ thời điểm ăn sau tham quan.
Nếu mưa nhỏ, chúng ta vẫn phải mang ô.|Even if it only rains a little, we should bring umbrellas.|“Even if” nghĩa là ngay cả khi; “should” là nên.
Đúng, đoạn đường từ trạm đến bảo tàng không có mái che.|Right, there's no shelter between the stop and the museum.|“There's no shelter” nghĩa là không có mái che; “between” chỉ khoảng giữa.
Tôi thấy kế hoạch mới vẫn khá thú vị.|I think the new plan still sounds fun.|“Still” là vẫn; “sounds fun” là nghe có vẻ thú vị.
Để hôm khác trời đẹp chúng ta đi dã ngoại.|We can have the picnic another day when the weather is nice.|“Another day” là hôm khác; “when” chỉ điều kiện thời tiết.
''',
    "a2-03-08": '''
Chúng ta có thể rủ thêm An đi cùng không?|Can we invite An to join us too?|“Invite ... to join us” là rủ tham gia; “too” là thêm nữa.
Được chứ, An cũng thích đi bộ đường dài.|Of course. An also likes hiking.|“Also” nghĩa là cũng; “hiking” là đi bộ đường dài.
Bạn có số điện thoại của An không?|Do you have An's phone number?|“An's” chỉ sở hữu; “phone number” là số điện thoại.
Tôi sẽ nhắn tin cho bạn ấy ngay.|I'll send An a message now.|“I'll” nói quyết định mới; “now” là ngay bây giờ.
Hãy nói rõ địa điểm và giờ gặp.|Tell An the meeting place and time.|“Meeting place” là điểm hẹn; “tell” là cho biết.
Chúng ta gặp nhau ở cổng công viên lúc bảy giờ.|We're meeting at the park gate at seven.|“Are meeting” dùng cho cuộc hẹn đã sắp xếp.
An có cần mang giày đi bộ không?|Does An need to bring walking shoes?|Sau “does” dùng “need” nguyên mẫu; “walking shoes” là giày đi bộ.
Có, đường mòn hơi nhiều đá.|Yes, the trail is a little rocky.|“A little rocky” nghĩa là hơi nhiều đá; “trail” là đường mòn.
An vừa trả lời tin nhắn của tôi.|An just replied to my message.|“Just replied” nói việc mới xảy ra; “to my message” là trả lời tin nhắn của tôi.
Bạn ấy muốn đi cùng chúng ta.|An wants to come with us.|“Wants to” đi với An số ít; “with us” là cùng chúng ta.
Nhưng An phải về nhà trước mười một giờ.|But An has to be home before eleven.|“Has to” nói việc bắt buộc; “before eleven” là trước mười một giờ.
Chúng ta có đủ thời gian cho cả chuyến đi không?|Do we have enough time for the whole walk?|“Enough time for” là đủ thời gian cho; “whole” là toàn bộ.
Tuyến đường ngắn chỉ mất một tiếng.|The short trail only takes an hour.|“Takes an hour” là mất một tiếng; “only” là chỉ.
Vậy ta chọn tuyến đường ngắn nhé.|Then let's choose the short trail.|“Then” rút ra quyết định; “let's” là cùng làm.
Tôi sẽ gửi bản đồ đường đi cho An.|I'll send An a map of the route.|“Send ... a map” là gửi bản đồ cho ai.
An hỏi liệu có thể rủ em gái đi cùng không.|An asks if her younger sister can come too.|“Asks if” dẫn câu hỏi có hoặc không; “too” là thêm.
Em gái An thích thiên nhiên chứ?|Does her sister enjoy nature?|“Does” đi với “her sister” số ít; “enjoy” là thích.
Có, em ấy rất thích ngắm chim.|Yes, she really likes watching birds.|Sau “likes” có thể dùng động từ thêm “-ing”.
Chúng ta vui khi có thêm hai người bạn.|We're happy to have two more people with us.|“Two more people” là thêm hai người; “with us” là đi cùng.
Tôi sẽ kiểm tra xem mọi người đã biết điểm hẹn chưa.|I'll check that everyone knows where to meet.|“Where to meet” là nơi gặp; “I'll check” là sẽ kiểm tra.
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
