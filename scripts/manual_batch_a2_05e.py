import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-05-12": '''
Hãy đọc câu chuyện về kỳ nghỉ của Vy.|Read the story about Vy's holiday.|“About” nêu chủ đề; “Vy's” chỉ sở hữu.
Vy và mẹ ở một căn nhà nhỏ gần núi.|Vy and her mother stayed in a small house near the mountains.|“Stayed in” là đã ở trong; “near” chỉ gần.
Ngôi nhà có mái màu nâu và cửa màu trắng.|The house had a brown roof and a white door.|“Had” kể đặc điểm đã thấy; “roof” là mái nhà.
Phòng của họ nhìn ra một khu vườn rau.|Their room looked out onto a vegetable garden.|“Looked out onto” nghĩa là có tầm nhìn ra.
Chủ nhà trồng cà chua và bí ngô.|The owner grew tomatoes and pumpkins.|“Grew” là quá khứ của “grow”, nghĩa là trồng.
Mỗi sáng, Vy giúp chủ nhà tưới cây.|Every morning, Vy helped the owner water the plants.|“Helped ... water” là giúp ai tưới; “every morning” là mỗi sáng.
Sau bữa sáng, Vy đi bộ trên con đường nhỏ.|After breakfast, Vy walked along a narrow path.|“Walked along” là đi dọc theo; “narrow path” là đường nhỏ.
Mẹ của Vy mang theo máy ảnh.|Vy’s mother brought her camera.|“Brought” là quá khứ của “bring”; “camera” là máy ảnh.
Họ chụp ảnh những ngọn đồi xanh.|They took photos of the green hills.|“Took photos of” là chụp ảnh đối tượng nào.
Buổi trưa, họ trở lại ngôi nhà để ăn.|At noon, they returned to the house for lunch.|“Returned to” là quay lại; “for lunch” nêu mục đích.
Chủ nhà nấu súp rau cho họ.|The owner cooked vegetable soup for them.|“For them” chỉ người được nấu cho.
Vy thích món súp vì rau rất tươi.|Vy liked the soup because the vegetables were fresh.|“Because” nêu lý do thích; “fresh” là tươi.
Buổi chiều, họ đến một thác nước gần đó.|In the afternoon, they visited a nearby waterfall.|“Nearby” nghĩa là gần đó; “visited” là đã đến thăm.
Họ nghe tiếng nước từ rất xa.|They heard the water from far away.|“Heard” là quá khứ của “hear”; “from far away” là từ xa.
Vy không xuống nước vì nước lạnh.|Vy didn't go into the water because it was cold.|Sau “didn't” dùng “go” nguyên mẫu; “because” nêu lý do.
Cô ấy ngồi trên một tảng đá và vẽ phong cảnh.|She sat on a rock and drew the view.|“Sat” và “drew” là quá khứ của “sit” và “draw”.
Buổi tối, hai mẹ con chơi cờ trong nhà.|In the evening, they played chess inside the house.|“Played chess” là chơi cờ; “inside” là bên trong.
Họ ở ngôi nhà đó hai đêm.|They stayed in the house for two nights.|“For two nights” chỉ thời gian lưu trú.
Vy thích nơi ở vì nó yên tĩnh.|Vy liked the place because it was peaceful.|“Because” giải thích lý do; “peaceful” là yên tĩnh.
Cô ấy muốn trở lại vào kỳ nghỉ sau.|She wants to return on her next holiday.|“Wants to return” là muốn quay lại; “next holiday” là kỳ nghỉ sau.
''',
    "a2-05-13": '''
Bạn đã ăn món gì ngon trong kỳ nghỉ?|What tasty food did you have on holiday?|“Did you have” hỏi món đã ăn; “on holiday” là trong kỳ nghỉ.
Tôi ăn một bát mì với rau và thịt.|I had a bowl of noodles with vegetables and meat.|“A bowl of” là một bát; “with” nêu thành phần.
Món mì có cay không?|Were the noodles spicy?|“Were” đi với “noodles” số nhiều; “spicy” là cay.
Không, nước dùng khá nhẹ vị.|No, the broth had a mild flavor.|“Mild flavor” nghĩa là vị nhẹ, không cay gắt.
Bạn thích điều gì nhất ở món đó?|What did you like most about it?|“Like most” hỏi điểm thích nhất; “about it” chỉ món ăn.
Tôi thích mùi thơm của rau tươi.|I liked the smell of the fresh vegetables.|“The smell of” là mùi của; “fresh” là tươi.
Tôi còn ăn một chiếc bánh nóng vào buổi sáng.|I also had a warm pastry in the morning.|“Also” là còn; “warm pastry” là bánh nướng ấm.
Bạn mua bánh ở đâu?|Where did you buy it?|“Where” hỏi nơi; “did ... buy” hỏi quá khứ.
Tôi mua ở một tiệm gần chợ.|I bought it at a shop near the market.|“Bought” là đã mua; “near” chỉ gần.
Điều gì thú vị nhất trong chuyến đi?|What was the most interesting part of the trip?|“Most interesting” là thú vị nhất; “part” là phần trải nghiệm.
Tôi được học làm chiếc bánh đó.|I learned how to make that pastry.|“Learned how to” nghĩa là học cách làm.
Người thợ cho tôi xem cách nhào bột.|The baker showed me how to knead the dough.|“Showed me how to” là chỉ cách; “knead” là nhào.
Tôi thử làm một chiếc bánh nhỏ.|I tried making a small pastry.|“Tried making” là thử làm một hoạt động mới.
Chiếc bánh của tôi không đẹp bằng bánh của người thợ.|Mine wasn't as pretty as the baker's.|“Not as ... as” so sánh; “mine” là bánh của tôi.
Nhưng nó vẫn có vị rất ngon.|But it still tasted very good.|“Still” nghĩa là vẫn; “tasted” chỉ mùi vị.
Bạn có mang công thức về không?|Did you bring the recipe home?|“Did ... bring” hỏi việc quá khứ; “recipe” là công thức.
Có, tôi đã viết công thức vào sổ.|Yes, I wrote it in my notebook.|“Wrote” là quá khứ của “write”; “it” thay cho công thức.
Bạn sẽ thử làm lại ở nhà chứ?|Will you try making it again at home?|“Will you” hỏi dự định; “again” là làm lại.
Có, tôi muốn làm cho cả gia đình ăn.|Yes, I want to make it for my family.|“For my family” chỉ người sẽ được ăn.
Tôi nghĩ họ sẽ thích món bánh đó.|I think they'll enjoy it.|“They'll enjoy” dự đoán gia đình sẽ thích; “it” thay cho món bánh.
''',
    "a2-05-14": '''
Kỳ nghỉ của tôi có hai ngày rất khác nhau.|My holiday had two very different days.|“Had” nói kỳ nghỉ đã qua; “different” là khác nhau.
Ngày đầu tiên trời nắng đẹp.|The first day was sunny.|“First day” là ngày đầu; “was” kể thời tiết đã qua.
Chúng tôi đi bộ đến một ngôi làng gần khách sạn.|We walked to a village near our hotel.|“Walked to” là đi bộ đến; “near” là gần.
Tôi mang theo máy ảnh để chụp cảnh.|I brought my camera to take pictures.|“To take” nêu mục đích mang máy ảnh.
Trên đường, dây giày của tôi bị đứt.|On the way, one of my shoelaces broke.|“Broke” là quá khứ của “break”; “on the way” là trên đường.
Tôi phải dừng lại và buộc hai đầu dây vào nhau.|I had to stop and tie the broken ends together.|“Had to” là đã phải; “tie ... together” là buộc hai đầu lại.
Bạn tôi đưa tôi một sợi dây dự phòng.|My friend gave me a spare lace.|“Spare” là dự phòng; “gave me” là đưa cho tôi.
Tôi thay dây mới rồi đi tiếp.|I changed the lace and kept walking.|“Kept walking” là tiếp tục đi bộ.
Chúng tôi vẫn đến ngôi làng đúng giờ.|We still reached the village on time.|“Still” là vẫn; “on time” là đúng giờ.
Tôi thấy chuyến đi bộ hôm đó rất vui.|I really enjoyed that walk.|“Enjoyed” là đã thích; “really” nhấn mạnh.
Ngày thứ hai trời nhiều mây và mát hơn.|The second day was cloudy and cooler.|“Cooler” so sánh nhiệt độ với ngày đầu.
Chúng tôi đi xe buýt đến bảo tàng.|We took a bus to a museum.|“Took a bus” là đã đi xe buýt.
Tôi để quên vé trong phòng khách sạn.|I left my ticket in the hotel room.|“Left” trong ngữ cảnh này là để quên.
Tôi phát hiện ra khi đã đến cổng bảo tàng.|I noticed when we reached the museum entrance.|“Noticed” là nhận ra; “when” chỉ thời điểm.
Tôi gọi cho mẹ, lúc đó mẹ còn ở khách sạn.|I called my mother, who was still at the hotel.|“Who was still” bổ sung thông tin về mẹ.
Mẹ tìm thấy vé trên bàn và chụp ảnh gửi tôi.|She found the ticket on the table and sent me a photo.|“Found” và “sent” kể hai việc mẹ làm.
Nhân viên cho tôi vào bằng ảnh vé.|The staff let me in with the photo of my ticket.|“Let me in” nghĩa là cho vào; “with” chỉ bằng chứng.
Ngày thứ hai yên tĩnh hơn ngày đầu.|The second day was quieter than the first.|“Quieter than” so sánh mức độ yên tĩnh.
Hai sự cố nhỏ đều được giải quyết nhanh.|Both small problems were solved quickly.|“Both” là cả hai; “were solved” là đã được giải quyết.
Tôi thích ngày đầu hơn vì được ở ngoài trời.|I preferred the first day because we spent time outdoors.|“Preferred” là thích hơn; “because” nêu lý do.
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
