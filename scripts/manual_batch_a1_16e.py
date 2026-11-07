import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-16-12": '''
Hãy đọc bảng thời tiết hôm nay.|Read today's weather chart.|“Today's” chỉ của hôm nay; “weather chart” là bảng thời tiết.
Bảng ghi buổi sáng trời mát.|The chart says it's cool in the morning.|“Says” dẫn thông tin trên bảng; “cool” là mát.
Buổi sáng thời tiết thế nào?|What is the weather like in the morning?|“What ... like” hỏi đặc điểm thời tiết.
Buổi sáng trời mát.|It's cool in the morning.|“It” là chủ ngữ giả cho thời tiết; “in the morning” chỉ thời gian.
Đến trưa, nhiệt độ tăng.|By noon, the temperature rises.|“By noon” là đến buổi trưa; “rises” là tăng.
Buổi trưa trời nóng.|It's hot at noon.|“Hot” là nóng; “at noon” chỉ buổi trưa.
Thời điểm nào nóng hơn?|Which time is hotter?|“Hotter” là dạng so sánh hơn của “hot”.
Buổi trưa nóng hơn buổi sáng.|Noon is hotter than the morning.|“Hotter than” là nóng hơn khi so hai thời điểm.
Hãy đọc câu về buổi tối.|Read the sentence about the evening.|“About the evening” nêu chủ đề câu.
Câu ghi: “Buổi tối trời lạnh.”|The sentence says, “It's cold in the evening.”|“The sentence says” dẫn nội dung đã viết.
Buổi tối có ấm không?|Is it warm in the evening?|Đảo “is” lên đầu để hỏi; “warm” là ấm.
Không, buổi tối trời lạnh.|No, it's cold in the evening.|“No” phủ định; “cold” nêu thông tin đúng.
Hãy chọn hình phù hợp với thời tiết buổi trưa.|Choose the picture that matches the noon weather.|“That matches” nghĩa là phù hợp với thông tin được đọc.
Hình có mặt trời phù hợp.|The picture with the sun matches.|“With the sun” chỉ hình có mặt trời; “matches” là phù hợp.
Bạn cần áo khoác lúc nào?|When do you need a coat?|“When” hỏi thời điểm; “need a coat” là cần áo khoác.
Tôi cần áo khoác vào buổi tối.|I need a coat in the evening.|“In the evening” chỉ lúc cần áo khoác.
Hãy đọc nhiệt độ ghi trên bảng.|Read the temperature on the chart.|“Temperature” là nhiệt độ; “on the chart” chỉ nơi ghi.
Buổi trưa là ba mươi độ.|It's thirty degrees at noon.|“Thirty degrees” là ba mươi độ; “at noon” là trưa.
Buổi tối là mười tám độ.|It's eighteen degrees in the evening.|“Eighteen degrees” là mười tám độ.
Hãy chọn thời điểm lạnh nhất.|Choose the coldest time.|“Coldest” là dạng so sánh nhất của “cold”.
''',
    "a1-16-13": '''
Hôm nay trời lạnh phải không?|It's cold today, isn't it?|Câu hỏi đuôi “isn't it?” dùng để xác nhận thời tiết.
Đúng, tôi sẽ mặc áo khoác.|Yes, I'll wear a coat.|“I'll” nói quyết định; “wear a coat” là mặc áo khoác.
Bạn có cần khăn quàng cổ không?|Do you need a scarf?|“Do you need” hỏi nhu cầu; “a scarf” là khăn quàng cổ.
Có, buổi sáng rất lạnh.|Yes, it's very cold in the morning.|“Very” tăng mức độ của “cold”.
Buổi chiều có thể ấm hơn.|It may be warmer in the afternoon.|“May be” chỉ khả năng; “warmer” là ấm hơn.
Tôi sẽ mang theo áo khoác nhẹ.|I'll bring a light jacket.|“Bring” là mang theo; “light jacket” là áo khoác mỏng.
Ngày mai trời nắng, bạn sẽ mặc gì?|It'll be sunny tomorrow. What will you wear?|“Will” hỏi lựa chọn trang phục trong tương lai.
Tôi sẽ mặc áo phông và đội mũ.|I'll wear a T-shirt and a hat.|“And” nối hai món; “wear a hat” là đội mũ.
Bạn thích mùa nào nhất?|Which season do you like best?|“Which season” hỏi chọn một mùa; “best” là thích nhất.
Tôi thích mùa xuân.|I like spring best.|“Best” nhấn mạnh đây là mùa thích nhất.
Vì sao bạn thích mùa xuân?|Why do you like spring?|“Why” hỏi lý do yêu thích.
Vì trời ấm và hoa nở.|Because it's warm and the flowers bloom.|“Because” nêu lý do; “and” nối hai ý.
Tôi thích mùa hè hơn.|I prefer summer.|“Prefer” nghĩa là thích hơn trong ngữ cảnh so sánh.
Bạn làm gì vào mùa hè?|What do you do in summer?|“In summer” chỉ mùa; “do” hỏi hoạt động.
Tôi đi bơi khi trời nóng.|I go swimming when it's hot.|“When” chỉ lúc trời nóng; “go swimming” là đi bơi.
Bạn mặc gì khi đi bơi?|What do you wear when you go swimming?|“When” chỉ tình huống; “wear” là mặc.
Tôi mặc đồ bơi.|I wear a swimsuit.|“A swimsuit” là một bộ đồ bơi.
Mùa thu bạn có cần áo len không?|Do you need a sweater in autumn?|“In autumn” chỉ mùa; “need” hỏi có cần không.
Đôi khi tôi cần áo len mỏng.|Sometimes I need a light sweater.|“Sometimes” là đôi khi; “light sweater” là áo len mỏng.
Chúng ta chọn quần áo theo thời tiết từng mùa.|We choose clothes for each season's weather.|“Each season's” chỉ thời tiết của từng mùa.
''',
    "a1-16-14": '''
Hãy viết dự báo cho sáng mai.|Write a forecast for tomorrow morning.|“For tomorrow morning” chỉ thời gian được dự báo.
Sáng mai trời sẽ nhiều mây.|It will be cloudy tomorrow morning.|“Will be” nói tương lai; “cloudy” là nhiều mây.
Nhiệt độ sẽ là hai mươi độ.|The temperature will be twenty degrees.|“Temperature” là nhiệt độ; “will be” chỉ dự báo.
Hãy viết dự báo cho buổi chiều.|Write the forecast for the afternoon.|“For the afternoon” chỉ thời gian buổi chiều.
Chiều mai có thể mưa.|It may rain tomorrow afternoon.|“May” chỉ khả năng; sau nó dùng “rain” nguyên mẫu.
Tôi sẽ mang ô khi ra ngoài.|I'll take an umbrella when I go out.|“When” chỉ lúc ra ngoài; “take an umbrella” là mang ô.
Hãy viết một hoạt động trong ngày mưa.|Write one activity for a rainy day.|“Rainy day” là ngày mưa; “one activity” là một hoạt động.
Tôi đọc sách khi trời mưa.|I read books when it rains.|“When it rains” chỉ lúc trời mưa.
Em tôi thích vẽ tranh trong nhà.|My younger sibling likes drawing indoors.|“Likes drawing” là thích vẽ; “indoors” là trong nhà.
Chúng tôi chơi cờ sau bữa trưa.|We play chess after lunch.|“After lunch” chỉ thời gian; “play chess” là chơi cờ.
Hãy viết việc bạn không làm khi mưa lớn.|Write what you don't do when it rains heavily.|“Don't do” phủ định; “heavily” chỉ mưa lớn.
Tôi không đá bóng ngoài sân.|I don't play soccer outside.|“Don't play” phủ định; “outside” là ngoài trời.
Tôi ở nhà khi sấm chớp.|I stay home during a thunderstorm.|“During” chỉ trong lúc; “thunderstorm” là cơn dông có sấm chớp.
Hãy xem dự báo trước khi đi học.|Check the forecast before going to school.|“Before going” chỉ xem trước khi đi.
Buổi sáng có mưa nhẹ.|There will be light rain in the morning.|“There will be” nói dự báo có mưa; “light rain” là mưa nhẹ.
Buổi chiều mưa sẽ tạnh.|The rain will stop in the afternoon.|“Will stop” nói mưa sẽ tạnh.
Tôi sẽ đi bộ khi trời ngừng mưa.|I'll go for a walk when it stops raining.|“Stops raining” là ngừng mưa; “when” chỉ thời điểm.
Đường còn ướt sau cơn mưa.|The road is still wet after the rain.|“Still wet” là vẫn còn ướt; “after” là sau.
Tôi đi ủng để chân khô.|I wear boots to keep my feet dry.|“To keep” nêu mục đích; “my feet dry” là chân khô.
Một ngày mưa vẫn có thể vui.|A rainy day can still be fun.|“Can still be” nghĩa là vẫn có thể; “fun” là vui.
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
