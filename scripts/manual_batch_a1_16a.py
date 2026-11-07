import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-15-15": '''
Cuối tuần bạn thích làm gì nhất?|What do you like doing most on weekends?|“Most” nhấn mạnh hoạt động thích nhất; “on weekends” chỉ cuối tuần.
Tôi thích chơi cầu lông với bạn.|I like playing badminton with my friends.|“Like playing” diễn tả sở thích; “with” chỉ người cùng chơi.
Bạn chơi ở đâu?|Where do you play?|“Where” hỏi địa điểm; “do you play” hỏi thói quen.
Chúng tôi chơi ở nhà thi đấu gần trường.|We play at the sports hall near school.|“At the sports hall” chỉ địa điểm; “near” là gần.
Bạn chơi vào ngày nào?|What day do you play?|“What day” hỏi ngày diễn ra hoạt động.
Chúng tôi chơi vào sáng thứ Bảy.|We play on Saturday mornings.|“On Saturday mornings” nói thói quen vào các sáng thứ Bảy.
Tôi cũng thích đọc sách vào Chủ nhật.|I also like reading on Sundays.|“Also” bổ sung sở thích; “on Sundays” là các Chủ nhật.
Bạn tham gia câu lạc bộ đọc sách à?|Are you in the reading club?|“Are you in” hỏi có tham gia câu lạc bộ không.
Đúng, tôi đến câu lạc bộ mỗi thứ Tư.|Yes, I go to the club every Wednesday.|“Every Wednesday” chỉ tần suất hằng tuần.
Mọi người làm gì ở đó?|What does everyone do there?|“Everyone” dùng như số ít nên câu hỏi có “does”.
Chúng tôi chọn sách và kể về câu chuyện.|We choose books and talk about the stories.|“And” nối hai hoạt động; “talk about” là kể hoặc bàn về.
Câu lạc bộ có nhiều bạn không?|Are there many members in the club?|“Are there” hỏi số lượng; “members” là thành viên.
Có, câu lạc bộ có mười thành viên.|Yes, the club has ten members.|“Has” đi với “the club” số ít; “members” số nhiều.
Bạn có muốn tham gia không?|Would you like to join?|“Would you like to” là lời mời lịch sự; “join” là tham gia.
Có, tôi thích đọc truyện phiêu lưu.|Yes, I like reading adventure stories.|“Adventure stories” là truyện phiêu lưu.
Buổi gặp tiếp theo diễn ra khi nào?|When is the next meeting?|“When” hỏi thời gian; “next meeting” là buổi gặp kế tiếp.
Chiều thứ Tư lúc bốn giờ.|On Wednesday afternoon at four.|“On” chỉ ngày; “at four” chỉ giờ.
Tôi có thể mang sách của mình không?|Can I bring my own book?|“Can I” hỏi có thể làm gì; “my own book” là sách của riêng tôi.
Được, hãy mang cuốn bạn thích nhất.|Yes, bring your favorite one.|“Favorite one” thay cho cuốn sách yêu thích.
Cuối tuần này, tôi sẽ kể cho bạn nghe về câu lạc bộ.|This weekend, I'll tell you more about the club.|“I'll tell you” nói dự định; “about” chỉ chủ đề.
''',
    "a1-16-01": '''
Một năm có bốn mùa.|There are four seasons in a year.|“There are” đi với số nhiều “four seasons”.
Mùa xuân là một mùa trong năm.|Spring is one of the seasons.|“One of the” đi với danh từ số nhiều “seasons”.
Nhiều cây ra hoa vào mùa xuân.|Many trees bloom in spring.|“In spring” chỉ mùa; “bloom” nghĩa là nở hoa.
Tôi thích ngắm hoa mùa xuân.|I like looking at spring flowers.|“Like looking at” diễn tả sở thích ngắm; “spring flowers” là hoa mùa xuân.
Sau mùa xuân là mùa hè.|Summer comes after spring.|“After” chỉ thứ tự các mùa.
Mùa hè thường nóng.|Summer is often hot.|“Often” chỉ điều thường xảy ra; “hot” là nóng.
Chúng tôi đi bơi vào mùa hè.|We go swimming in summer.|“In summer” chỉ mùa; “go swimming” là đi bơi.
Ngày mùa hè có thể dài.|Summer days can be long.|“Can be” chỉ khả năng; “summer days” là những ngày hè.
Sau mùa hè là mùa thu.|Autumn comes after summer.|“Autumn” là mùa thu; “after” chỉ thứ tự.
Ở nhiều nơi, lá đổi màu vào mùa thu.|In many places, leaves change color in autumn.|“In many places” giới hạn nhận xét; “change color” là đổi màu.
Tôi thích không khí mát của mùa thu.|I like the cool autumn air.|“Cool” là mát; “autumn air” là không khí mùa thu.
Mùa thu đến trước mùa đông.|Autumn comes before winter.|“Before” chỉ thứ tự các mùa.
Mùa đông là mùa cuối trong năm.|Winter is the last season of the year.|“Last season” là mùa cuối; “of the year” là trong năm.
Mùa đông lạnh ở nhiều nơi.|Winter is cold in many places.|“In many places” tránh nói thời tiết mọi nơi đều giống nhau.
Tôi mặc áo khoác vào mùa đông.|I wear a coat in winter.|“In winter” chỉ mùa; “wear a coat” là mặc áo khoác.
Ở một số nơi có tuyết vào mùa đông.|It snows in winter in some places.|“In some places” chỉ ở một số nơi; “snows” là có tuyết rơi.
Bạn thích mùa nào nhất?|Which season do you like best?|“Which season” hỏi chọn một mùa; “best” là thích nhất.
Tôi thích mùa xuân nhất.|I like spring best.|“Best” sau tên mùa nhấn mạnh thích nhất.
Em gái tôi thích mùa hè.|My younger sister likes summer.|“Likes” đi với chủ ngữ số ít.
Mỗi mùa có thời tiết khác nhau.|Each season has different weather.|“Each season” số ít đi với “has”; “different” là khác nhau.
''',
    "a1-16-02": '''
Hôm nay trời nắng.|It's sunny today.|“It” là chủ ngữ giả khi nói thời tiết; “sunny” là nắng.
Mặt trời đang chiếu sáng.|The sun is shining.|“Is shining” chỉ ánh nắng đang chiếu lúc này.
Tôi đội mũ khi trời nắng.|I wear a hat when it's sunny.|“When” chỉ lúc trời nắng; “wear a hat” là đội mũ.
Hôm qua trời mưa.|It rained yesterday.|“Rained” là quá khứ của “rain”; “yesterday” là hôm qua.
Bây giờ trời đang mưa.|It's raining now.|“Is raining” diễn tả mưa đang diễn ra.
Bạn có mang ô không?|Do you have an umbrella?|“An” đứng trước “umbrella” vì âm đầu là nguyên âm.
Tôi cần áo mưa để đi học.|I need a raincoat for school.|“Need” chỉ nhu cầu; “raincoat” là áo mưa.
Sáng nay trời không mưa.|It isn't raining this morning.|“Isn't raining” phủ định việc đang mưa vào sáng nay.
Buổi chiều trời có thể mưa.|It may rain this afternoon.|Sau “may” dùng động từ nguyên mẫu “rain”.
Hãy nhìn những đám mây đen.|Look at the dark clouds.|“Look at” là nhìn; “dark clouds” là mây đen.
Trời nhiều mây nhưng chưa mưa.|It's cloudy, but it isn't raining yet.|“But” nối hai ý; “yet” nghĩa là chưa đến lúc này.
Bạn thích ngày nắng hay ngày mưa?|Do you prefer sunny days or rainy days?|“Prefer A or B” hỏi chọn giữa hai loại ngày.
Tôi thích ngày nắng.|I prefer sunny days.|“Sunny days” nói chung về những ngày nắng.
Em trai tôi thích ngắm mưa.|My younger brother likes watching the rain.|“Likes watching” là thích ngắm; “the rain” là cơn mưa.
Chúng tôi ở trong nhà khi mưa lớn.|We stay indoors when it rains heavily.|“Heavily” bổ nghĩa cho “rains”, nghĩa là mưa lớn.
Sau cơn mưa, trời lại nắng.|After the rain, it's sunny again.|“After the rain” chỉ sau cơn mưa; “again” là lại.
Đường ướt vì trời mưa.|The road is wet because it rained.|“Because” nêu nguyên nhân; “rained” chỉ mưa đã xảy ra.
Hãy xem thời tiết trước khi ra ngoài.|Check the weather before going outside.|“Before going outside” là trước khi ra ngoài.
Ngày mai có nắng không?|Will it be sunny tomorrow?|“Will it be” hỏi thời tiết tương lai; “tomorrow” là ngày mai.
Tôi hy vọng ngày mai trời nắng.|I hope it will be sunny tomorrow.|“Hope” diễn tả mong muốn; “will be” nói tương lai.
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
