import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-03-09": '''
Chào Minh, cuối tuần này bạn có rảnh không?|Hi Minh, are you free this weekend?|“Are you free” hỏi thời gian rảnh; “this weekend” là cuối tuần này.
Mình muốn rủ bạn đi hội sách.|I'd like to invite you to the book fair.|“I'd like to” nêu mong muốn lịch sự; “book fair” là hội sách.
Hội sách ở trung tâm văn hóa.|The book fair is at the cultural center.|“At” chỉ địa điểm diễn ra sự kiện.
Nó mở cửa lúc chín giờ sáng thứ Bảy.|It opens at nine on Saturday morning.|Thì hiện tại diễn tả giờ mở cửa theo lịch.
Bạn có muốn đi cùng mình không?|Would you like to come with me?|“Would you like to” là lời mời lịch sự.
Mình rảnh vào chiều thứ Bảy, còn buổi sáng thì bận.|I'm free on Saturday afternoon, but I'm busy in the morning.|“But” nối hai thời điểm khác nhau.
Chúng ta có thể gặp lúc hai giờ không?|Could we meet at two o'clock?|“Could we” đề nghị một cách lịch sự; “at” chỉ giờ.
Được, hai giờ rất hợp với mình.|Sure, two o'clock works well for me.|“Works well for me” nghĩa là phù hợp với tôi.
Mình sẽ đợi bạn ở cổng chính.|I'll wait for you at the main entrance.|“Wait for you” là chờ bạn; “main entrance” là cổng chính.
Cổng chính nằm cạnh trạm xe buýt.|The main entrance is next to the bus stop.|“Next to” chỉ vị trí sát bên.
Bạn có cần chỉ đường không?|Do you need directions?|“Directions” là chỉ dẫn đường đi; “do you need” hỏi nhu cầu.
Không cần, mình biết đường.|No, I know the way.|“Know the way” nghĩa là biết đường đi.
Vé vào cửa có mất tiền không?|Do we have to pay to get in?|“Have to pay” là phải trả tiền; “get in” là vào cửa.
Không, hội sách vào cửa miễn phí.|No, entry to the book fair is free.|“Entry” là việc vào cửa; “is free” là miễn phí.
Mình sẽ mang theo một ít tiền mua sách.|I'll bring some money to buy books.|“To buy” nêu mục đích mang tiền.
Mình cũng định tìm một cuốn sách nấu ăn.|I'm also planning to look for a cookbook.|“Planning to” nói dự định; “cookbook” là sách nấu ăn.
Nếu đến muộn, mình sẽ nhắn tin cho bạn.|If I'm late, I'll send you a message.|“If” nêu điều kiện; “I'll” nói hành động khi xảy ra.
Mình sẽ giữ điện thoại bên mình.|I'll keep my phone with me.|“Keep ... with me” là giữ bên mình.
Vậy hẹn gặp bạn lúc hai giờ chiều thứ Bảy.|See you at two on Saturday afternoon, then.|“See you” xác nhận cuộc hẹn; “at” chỉ giờ.
Mình rất mong được cùng bạn xem sách.|I'm looking forward to looking at books with you.|Sau “look forward to” dùng động từ thêm “-ing”.
''',
    "a2-03-10": '''
Cuối tuần này tôi sẽ dành thời gian cho gia đình.|I'm going to spend this weekend with my family.|“Be going to” nói kế hoạch; “spend ... with” là dành thời gian cùng.
Sáng thứ Bảy, chúng tôi sẽ đi chợ nông sản.|On Saturday morning, we're going to the farmers' market.|“Farmers' market” là chợ nông sản; “on” đi với ngày.
Mẹ tôi muốn mua rau tươi.|My mother wants to buy fresh vegetables.|“Wants to” đi với chủ ngữ số ít; “fresh” là tươi.
Tôi sẽ chọn trái cây cho bữa trưa.|I'll choose fruit for lunch.|“I'll choose” nói phần việc dự định làm; “for lunch” nêu mục đích.
Sau đó chúng tôi sẽ về nhà nấu ăn.|After that, we'll go home and cook.|“After that” chỉ bước tiếp theo của kế hoạch.
Buổi chiều tôi định gặp bạn ở thư viện.|In the afternoon, I plan to meet a friend at the library.|“Plan to” diễn tả dự định; “at” chỉ nơi gặp.
Chúng tôi cần chuẩn bị cho bài thuyết trình.|We need to prepare for our presentation.|“Need to” nêu việc cần làm; “prepare for” là chuẩn bị cho.
Tôi sẽ mang máy tính xách tay.|I'll bring my laptop.|“Bring” là mang theo; “laptop” là máy tính xách tay.
Chúng tôi sẽ làm việc đến khoảng bốn giờ.|We'll work until about four o'clock.|“Until” chỉ mốc kết thúc; “about” là khoảng.
Tối thứ Bảy, tôi muốn xem phim ở nhà.|On Saturday evening, I'd like to watch a movie at home.|“I'd like to” là muốn; “at home” chỉ nơi.
Tôi sẽ hỏi em gái muốn xem phim gì.|I'll ask my younger sister which movie she wants to watch.|“Which movie” hỏi phim cụ thể; “wants to watch” là muốn xem.
Chủ nhật, cả nhà dự định đi thăm ông bà.|On Sunday, the whole family plans to visit my grandparents.|“Plans to visit” là dự định đến thăm.
Ông bà sống cách nhà tôi một tiếng đi xe.|They live an hour's drive from my house.|“An hour's drive” chỉ khoảng cách tính theo thời gian đi xe.
Chúng tôi sẽ khởi hành sau bữa sáng.|We'll leave after breakfast.|“We'll leave” nói kế hoạch khởi hành; “after” chỉ thứ tự.
Tôi muốn mang cho bà vài bức ảnh mới.|I want to bring my grandmother some new photos.|“Bring someone something” là mang vật gì cho ai.
Ông thường kể chuyện khi chúng tôi đến chơi.|My grandfather often tells stories when we visit.|“Often” chỉ thói quen; “when” nêu lúc xảy ra.
Chúng tôi sẽ ăn trưa cùng ông bà.|We'll have lunch with my grandparents.|“Have lunch with” là ăn trưa cùng ai.
Tôi cần về trước tối để chuẩn bị đi học.|I need to get home before evening to prepare for school.|“To prepare for school” nêu mục đích về sớm.
Tối Chủ nhật, tôi sẽ kiểm tra cặp sách.|On Sunday evening, I'll check my schoolbag.|“I'll check” nói việc sẽ làm; “on” đi với tối cụ thể.
Tôi mong có một cuối tuần vừa vui vừa hữu ích.|I hope to have a fun and useful weekend.|“Hope to have” là mong có; hai tính từ mô tả cuối tuần.
''',
    "a2-03-11": '''
Bạn có ý tưởng gì cho cuối tuần không?|Do you have any ideas for the weekend?|“Any ideas” hỏi có gợi ý nào; “for” chỉ dịp cuối tuần.
Tôi nghĩ chúng ta có thể đi xem triển lãm ảnh.|I think we could visit the photo exhibition.|“Could” gợi ý khả năng; “photo exhibition” là triển lãm ảnh.
Nghe thú vị đấy, nó ở đâu?|That sounds interesting. Where is it?|“Sounds interesting” là nghe thú vị; “where” hỏi nơi.
Nó ở thư viện thành phố.|It's at the city library.|“At” chỉ địa điểm; “city library” là thư viện thành phố.
Bạn rảnh vào thứ Bảy không?|Are you free on Saturday?|“Are you free” hỏi có rảnh; “on” đi với ngày.
Buổi sáng tôi bận, nhưng chiều thì rảnh.|I'm busy in the morning, but I'm free in the afternoon.|“But” đối chiếu buổi sáng và buổi chiều.
Vậy hai giờ chiều được không?|Would two in the afternoon work?|“Would ... work?” hỏi giờ hẹn có phù hợp không.
Được, tôi có thể đến đó lúc hai giờ.|Yes, I can get there at two.|“Can get there” là có thể đến nơi; “at” chỉ giờ.
Triển lãm có cần mua vé không?|Do we need tickets for the exhibition?|“Need tickets” hỏi có cần vé; “for” chỉ sự kiện.
Không, vào cửa hoàn toàn miễn phí.|No, admission is completely free.|“Admission” là việc vào cửa; “completely free” là hoàn toàn miễn phí.
Chúng ta sẽ ở đó bao lâu?|How long will we stay there?|“How long” hỏi thời lượng; “will” hỏi kế hoạch.
Khoảng một tiếng là đủ.|About an hour should be enough.|“Should be enough” nghĩa là có lẽ đủ.
Sau đó chúng ta có thể uống cà phê.|After that, we could get some coffee.|“After that” chỉ việc sau; “could” là lời gợi ý.
Quán gần thư viện có chỗ ngồi ngoài trời.|The café near the library has outdoor seats.|“Near the library” chỉ vị trí; “outdoor seats” là chỗ ngồi ngoài trời.
Nếu trời mưa thì sao?|What if it rains?|“What if” hỏi cách xử lý một tình huống có thể xảy ra.
Chúng ta có thể ngồi bên trong quán.|We can sit inside the café.|“Inside” chỉ vị trí bên trong; “can” nói phương án.
Tôi có thể rủ em trai đi cùng không?|Can I invite my younger brother too?|“Can I” hỏi xin ý kiến; “too” là cùng đi thêm.
Được chứ, em ấy cũng thích chụp ảnh mà.|Of course. He likes photography too.|“Photography” là việc chụp ảnh; “too” là cũng.
Tôi sẽ nhắn tin xác nhận giờ với bạn.|I'll message you to confirm the time.|“To confirm” nêu mục đích nhắn tin; “I'll” nói việc sẽ làm.
Tốt, hẹn gặp bạn chiều thứ Bảy.|Great. See you on Saturday afternoon.|“See you” dùng để kết thúc bằng lời hẹn.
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
