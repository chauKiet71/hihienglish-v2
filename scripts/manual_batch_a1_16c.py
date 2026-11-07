import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-16-06": '''
Bạn thích mùa nào nhất?|Which season do you like best?|“Which season” hỏi chọn một mùa; “best” nhấn mạnh thích nhất.
Tôi thích mùa xuân nhất.|I like spring best.|“Best” đứng sau mùa để chỉ thích nhất.
Vì sao bạn thích mùa xuân?|Why do you like spring?|“Why” hỏi lý do; “spring” là mùa xuân.
Vì hoa nở vào mùa xuân.|Because flowers bloom in spring.|“Because” nêu lý do; “in spring” chỉ mùa.
Mùa hè là mùa yêu thích của em trai tôi.|Summer is my younger brother's favorite season.|“Brother's” chỉ sở hữu; “favorite season” là mùa yêu thích.
Em ấy thích bơi khi trời nóng.|He likes swimming when it's hot.|“When” chỉ lúc trời nóng; “likes swimming” là thích bơi.
Chị tôi thích mùa thu.|My older sister likes autumn.|“Likes” đi với chủ ngữ số ít; “autumn” là mùa thu.
Chị thích không khí mát mẻ.|She likes the cool air.|“Cool air” là không khí mát; “the” chỉ không khí trong mùa vừa nói.
Bố tôi thích mùa đông.|My father likes winter.|“Likes” đi với chủ ngữ số ít; “winter” là mùa đông.
Bố thích uống trà nóng khi trời lạnh.|He likes drinking hot tea when it's cold.|“When” chỉ lúc trời lạnh; “hot tea” là trà nóng.
Mẹ tôi thích mùa xuân và mùa thu.|My mother likes spring and autumn.|“And” nối hai mùa mẹ thích.
Mẹ không thích ngày quá nóng.|She doesn't like very hot days.|Sau “doesn't” dùng động từ nguyên mẫu “like”.
Tôi thích nhìn cây xanh vào mùa xuân.|I like seeing green trees in spring.|“Like seeing” nói sở thích ngắm; “in spring” chỉ mùa.
Tôi thích ăn kem vào mùa hè.|I like eating ice cream in summer.|“In summer” chỉ mùa; “ice cream” là kem.
Mùa thu tôi thích đi bộ trong công viên.|In autumn, I like walking in the park.|“In autumn” chỉ mùa; “like walking” là thích đi bộ.
Mùa đông tôi thích ở nhà đọc sách.|In winter, I like reading at home.|“At home” là ở nhà; “in winter” chỉ mùa.
Ở nơi tôi sống, mùa hè thường có mưa.|Where I live, it often rains in summer.|“Where I live” giới hạn địa điểm; “often” chỉ thường xảy ra.
Tôi vẫn thích mùa hè vì được nghỉ học.|I still like summer because I have a school break.|“Because” nêu lý do; “still” là vẫn.
Mỗi người có một mùa yêu thích khác nhau.|Everyone has a different favorite season.|“Everyone” dùng như số ít nên đi với “has”.
Mùa nào cũng có điều thú vị.|Every season has something interesting.|“Every season” số ít đi với “has”; “something interesting” là điều thú vị.
''',
    "a1-16-07": '''
Hãy đọc dự báo thời tiết hôm nay.|Read today's weather forecast.|“Today's” chỉ của hôm nay; “weather forecast” là dự báo thời tiết.
Dự báo ghi: “Buổi sáng trời nắng.”|The forecast says, “It'll be sunny in the morning.”|“Says” dẫn nội dung dự báo; “it'll be” nói tương lai gần.
Buổi sáng thời tiết thế nào?|What will the weather be like in the morning?|“What ... be like” hỏi đặc điểm thời tiết.
Buổi sáng trời sẽ nắng.|It will be sunny in the morning.|“Will be” nói thời tiết sắp tới; “sunny” là nắng.
Dự báo ghi chiều nay có mưa.|The forecast says it will rain this afternoon.|“Will rain” nói dự báo mưa; “this afternoon” là chiều nay.
Bạn có cần mang ô không?|Do you need to bring an umbrella?|“Need to bring” nghĩa là cần mang theo; “an” đứng trước “umbrella”.
Có, tôi sẽ mang ô.|Yes, I'll bring an umbrella.|“I'll” diễn tả quyết định; “bring” là mang theo.
Hãy xem nhiệt độ trên bảng.|Look at the temperature on the chart.|“On the chart” chỉ nơi ghi nhiệt độ; “look at” là xem.
Buổi trưa là ba mươi độ.|It will be thirty degrees at noon.|“Degrees” là độ, số nhiều; “at noon” là buổi trưa.
Buổi tối là hai mươi bốn độ.|It will be twenty-four degrees in the evening.|“In the evening” chỉ buổi tối; “will be” là sẽ là.
Thời điểm nào nóng hơn?|Which time will be hotter?|“Hotter” là nóng hơn khi so hai thời điểm.
Buổi trưa nóng hơn buổi tối.|Noon will be hotter than the evening.|“Hotter than” là nóng hơn.
Dự báo ngày mai có nhiều mây.|The forecast says it will be cloudy tomorrow.|“Cloudy” nghĩa là nhiều mây; “tomorrow” là ngày mai.
Ngày mai có mưa không?|Will it rain tomorrow?|“Will it rain” hỏi dự báo mưa trong tương lai.
Dự báo chưa nói có mưa.|The forecast doesn't say it will rain.|“Doesn't say” nghĩa là không ghi hoặc không nói điều đó.
Hãy đọc dự báo cho cuối tuần.|Read the forecast for the weekend.|“For the weekend” chỉ khoảng thời gian được dự báo.
Thứ Bảy sẽ ấm và có nắng.|Saturday will be warm and sunny.|“Warm and sunny” nối hai đặc điểm thời tiết.
Chủ nhật có thể có gió.|It may be windy on Sunday.|“May be” chỉ khả năng; “windy” là có gió.
Bạn muốn đi chơi vào ngày nào?|Which day would you like to go out?|“Which day” hỏi chọn ngày; “would you like” lịch sự.
Tôi chọn thứ Bảy vì thời tiết đẹp.|I choose Saturday because the weather will be nice.|“Because” nêu lý do; “will be” nói dự báo.
''',
    "a1-16-08": '''
Hôm nay trời mưa.|It's raining today.|“Is raining” diễn tả mưa đang diễn ra.
Tôi ở trong nhà khi mưa lớn.|I stay indoors when it rains heavily.|“When” chỉ lúc mưa lớn; “indoors” là trong nhà.
Tôi thích đọc sách vào ngày mưa.|I like reading on rainy days.|“On rainy days” chỉ những ngày có mưa.
Em trai tôi vẽ tranh ở bàn.|My younger brother draws at the table.|“Draws” đi với chủ ngữ số ít; “at the table” chỉ nơi.
Chúng tôi chơi cờ cùng nhau.|We play chess together.|“Together” là cùng nhau; “play chess” là chơi cờ.
Mẹ tôi pha trà nóng.|My mother makes hot tea.|“Makes tea” là pha trà; “hot” đứng trước danh từ.
Tôi ngồi gần cửa sổ và nghe mưa.|I sit by the window and listen to the rain.|“By the window” nghĩa là gần cửa sổ; “listen to” là lắng nghe.
Bạn làm gì khi trời mưa?|What do you do when it rains?|“When it rains” hỏi hoạt động trong lúc mưa.
Tôi thường xem phim với gia đình.|I usually watch a movie with my family.|“Usually” chỉ thói quen; “with” chỉ người cùng xem.
Tôi không chơi bóng đá ngoài trời.|I don't play soccer outside.|“Don't play” phủ định hoạt động; “outside” là ngoài trời.
Chúng tôi có thể tập thể dục trong nhà.|We can exercise indoors.|Sau “can” dùng động từ nguyên mẫu “exercise”.
Tôi giúp bố nấu bữa trưa.|I help my father make lunch.|“Help ... make” là giúp ai chuẩn bị món ăn.
Buổi chiều tôi làm bài tập.|In the afternoon, I do my homework.|“In the afternoon” chỉ buổi chiều; “do homework” là làm bài tập.
Nếu mưa nhỏ, tôi mặc áo mưa ra ngoài.|If it rains lightly, I put on a raincoat and go out.|“If” nêu điều kiện; “put on” là mặc vào.
Tôi đi ủng để chân không bị ướt.|I wear boots to keep my feet dry.|“To keep” nêu mục đích; “my feet dry” là chân khô.
Tôi mang ô khi đi đến cửa hàng.|I take an umbrella when I go to the store.|“When” chỉ lúc đi cửa hàng; “take an umbrella” là mang ô.
Trở về nhà, tôi lau khô đôi giày.|When I get home, I dry my shoes.|“When I get home” chỉ lúc về nhà; “dry” ở đây là lau cho khô.
Chúng tôi nghe nhạc trong lúc chờ hết mưa.|We listen to music while we wait for the rain to stop.|“While” chỉ hai việc diễn ra cùng lúc.
Mưa tạnh rồi, chúng tôi ra vườn.|The rain has stopped, so we go into the garden.|“Has stopped” nói mưa đã tạnh; “so” chỉ kết quả.
Tôi thích những ngày mưa yên tĩnh.|I like quiet rainy days.|“Quiet” và “rainy” cùng bổ nghĩa cho “days”.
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
