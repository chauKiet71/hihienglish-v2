import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-16-09": '''
Hôm nay trời nắng đẹp.|It's sunny and pleasant today.|“Sunny and pleasant” tả trời nắng dễ chịu.
Tôi muốn ra công viên.|I want to go to the park.|“Want to go” diễn tả mong muốn đến nơi nào.
Tôi đội mũ trước khi ra ngoài.|I put on a hat before going outside.|“Put on” là đội vào; “before going outside” chỉ thời điểm.
Em gái tôi mang theo chai nước.|My younger sister brings a water bottle.|“Brings” đi với chủ ngữ số ít; “water bottle” là chai nước.
Chúng tôi đi bộ dưới bóng cây.|We walk in the shade of the trees.|“In the shade of” nghĩa là dưới bóng mát.
Bạn tôi đạp xe trên đường nhỏ.|My friend cycles on the small path.|“Cycles” là đạp xe; “on the path” chỉ nơi đi.
Chúng tôi chơi cầu lông vào buổi sáng.|We play badminton in the morning.|“In the morning” chỉ thời gian; “play badminton” là chơi cầu lông.
Buổi trưa chúng tôi nghỉ trong nhà.|At noon, we rest indoors.|“At noon” là buổi trưa; “indoors” là trong nhà.
Tôi uống nước sau khi chơi.|I drink water after playing.|“After playing” chỉ thời điểm sau khi chơi.
Bố tôi làm vườn khi trời nắng.|My father gardens when it's sunny.|“Gardens” là làm vườn; “when” chỉ lúc thời tiết nắng.
Bố tưới cây vào sáng sớm.|He waters the plants early in the morning.|“Waters” là tưới; “early in the morning” là sáng sớm.
Mẹ tôi phơi quần áo ngoài sân.|My mother hangs the clothes outside to dry.|“To dry” nêu mục đích phơi; “outside” là ngoài trời.
Nắng giúp quần áo khô nhanh.|The sun helps the clothes dry quickly.|“Helps ... dry” là giúp khô; “quickly” là nhanh.
Chiều nay chúng tôi đi dã ngoại.|We're having a picnic this afternoon.|Hiện tại tiếp diễn diễn tả kế hoạch đã định cho chiều nay.
Tôi mang bánh mì kẹp và trái cây.|I bring sandwiches and fruit.|“And” nối đồ ăn; “fruit” nói chung về trái cây.
Chúng tôi ngồi trên tấm thảm.|We sit on a picnic blanket.|“On” chỉ vị trí ngồi; “picnic blanket” là thảm dã ngoại.
Tôi nhìn thấy bầu trời xanh.|I can see the blue sky.|“Can see” là có thể nhìn thấy; “blue” chỉ màu trời.
Trời nóng hơn nên chúng tôi vào bóng râm.|It gets hotter, so we move into the shade.|“So” chỉ kết quả; “shade” là bóng râm.
Tôi bôi kem chống nắng trước khi chơi tiếp.|I put on sunscreen before playing again.|“Put on sunscreen” là bôi kem chống nắng; “again” là lại.
Một ngày nắng thật vui khi chúng tôi chơi cùng nhau.|A sunny day is fun when we play together.|“When” chỉ lúc; “together” nghĩa là cùng nhau.
''',
    "a1-16-10": '''
Tôi sống ở một thị trấn nhỏ.|I live in a small town.|“Live in” chỉ nơi ở; “small town” là thị trấn nhỏ.
Thời tiết ở đây thay đổi theo mùa.|The weather here changes with the seasons.|“Changes with” là thay đổi theo; “seasons” là các mùa.
Mùa xuân thường ấm.|Spring is usually warm.|“Usually” chỉ điều thường xảy ra; “warm” là ấm.
Buổi sáng mùa xuân có thể mát.|Spring mornings can be cool.|“Can be” chỉ khả năng; “cool” là mát.
Mùa hè ở đây nóng.|Summer is hot here.|“Here” giới hạn nhận xét tại nơi tôi sống.
Trời thường mưa vào buổi chiều mùa hè.|It often rains on summer afternoons.|“Often” chỉ tần suất; “on summer afternoons” chỉ thời điểm.
Chúng tôi mang ô khi ra ngoài.|We take umbrellas when we go out.|“When” chỉ lúc ra ngoài; “take” là mang theo.
Sau mưa, không khí mát hơn.|After the rain, the air is cooler.|“Cooler” là mát hơn; “after the rain” chỉ thời gian.
Mùa thu thường ít mưa hơn.|Autumn is usually less rainy.|“Less rainy” nghĩa là ít mưa hơn.
Tôi thích đi bộ vào buổi chiều mùa thu.|I like walking on autumn afternoons.|“On autumn afternoons” chỉ những buổi chiều mùa thu.
Mùa đông ở đây khá lạnh.|Winter is quite cold here.|“Quite” là khá; “here” chỉ nơi nói đến.
Tôi mặc áo khoác vào mùa đông.|I wear a coat in winter.|“In winter” chỉ mùa; “wear a coat” là mặc áo khoác.
Nơi tôi sống không có tuyết.|It doesn't snow where I live.|“Doesn't snow” là không có tuyết rơi; “where I live” chỉ nơi ở.
Bạn tôi sống ở nơi lạnh hơn.|My friend lives in a colder place.|“Colder” là lạnh hơn; “lives” đi với chủ ngữ số ít.
Ở chỗ bạn ấy, mùa đông có tuyết.|It snows there in winter.|“There” chỉ nơi bạn sống; “in winter” chỉ mùa.
Hôm nay thị trấn tôi nhiều mây.|It's cloudy in my town today.|“Cloudy” nghĩa là nhiều mây; “in my town” chỉ địa điểm.
Ngày mai có thể nắng.|It may be sunny tomorrow.|“May be” chỉ khả năng; “tomorrow” là ngày mai.
Tôi xem dự báo thời tiết mỗi sáng.|I check the weather forecast every morning.|“Every morning” chỉ thói quen; “weather forecast” là dự báo.
Tôi chọn quần áo theo thời tiết.|I choose my clothes for the weather.|“For the weather” nói quần áo phù hợp với thời tiết.
Tôi thích thời tiết mát ở nơi mình sống.|I like the cool weather where I live.|“Where I live” xác định thời tiết tại nơi tôi ở.
''',
    "a1-16-11": '''
Tôi nghe thấy từ “spring”.|I hear the word “spring”.|“Spring” là mùa xuân; “the word” giới thiệu từ được nghe.
Người nói thích hoa mùa xuân.|The speaker likes spring flowers.|“Spring flowers” là hoa mùa xuân; “likes” đi với chủ ngữ số ít.
Tôi nghe thấy từ “summer”.|I hear the word “summer”.|“Summer” là mùa hè.
Người nói đi bơi vào mùa hè.|The speaker goes swimming in summer.|“In summer” chỉ mùa; “goes swimming” là đi bơi.
Tôi nghe thấy từ “autumn”.|I hear the word “autumn”.|“Autumn” là mùa thu.
Người nói bảo mùa thu mát.|The speaker says autumn is cool.|“Says” tường thuật điều người nói nhắc đến; “cool” là mát.
Tôi nghe thấy từ “winter”.|I hear the word “winter”.|“Winter” là mùa đông.
Người nói mặc áo khoác vào mùa đông.|The speaker wears a coat in winter.|“Wears” đi với chủ ngữ số ít; “in winter” chỉ mùa.
Tôi nghe thấy từ “sunny”.|I hear the word “sunny”.|“Sunny” nghĩa là trời nắng.
Hôm nay trời nắng.|It's sunny today.|“It” là chủ ngữ giả khi nói thời tiết; “sunny” là nắng.
Tôi nghe thấy từ “rainy”.|I hear the word “rainy”.|“Rainy” nghĩa là có mưa.
Ngày mai có thể mưa.|It may be rainy tomorrow.|“May be” chỉ khả năng; “tomorrow” là ngày mai.
Người nói nhắc đến một chiếc ô.|The speaker mentions an umbrella.|“Mentions” là nhắc đến; “an umbrella” là một chiếc ô.
Chiếc ô được dùng vào ngày mưa.|The umbrella is used on rainy days.|“On rainy days” chỉ những ngày mưa.
Tôi nghe thấy câu: “Trời đang mưa.”|I hear the sentence, “It's raining.”|“Is raining” diễn tả mưa đang diễn ra.
Người nói ở trong nhà khi trời mưa.|The speaker stays indoors when it rains.|“When it rains” chỉ lúc trời mưa; “indoors” là trong nhà.
Tôi nghe thấy câu: “Hôm nay trời nắng.”|I hear the sentence, “It's sunny today.”|“The sentence” giới thiệu cả câu được nghe.
Hãy chọn hình bầu trời có nắng.|Choose the picture of a sunny sky.|“Sunny sky” là bầu trời có nắng; “choose” là chọn.
Hãy viết tên mùa được nhắc đến.|Write the name of the season mentioned.|“Mentioned” nghĩa là được nhắc đến; “season” là mùa.
Tôi nghe thấy hai mùa: xuân và hè.|I hear two seasons: spring and summer.|Dấu hai chấm giới thiệu hai mùa được liệt kê.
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
