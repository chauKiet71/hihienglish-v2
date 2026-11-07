import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-16-03": '''
Hôm nay trời nóng.|It's hot today.|“It” là chủ ngữ giả khi nói thời tiết; “hot” là nóng.
Buổi trưa trời rất nóng.|It's very hot at noon.|“Very” tăng mức độ của “hot”; “at noon” là buổi trưa.
Tôi uống nhiều nước khi trời nóng.|I drink plenty of water when it's hot.|“When” chỉ lúc trời nóng; “plenty of water” là nhiều nước.
Đừng đứng lâu dưới nắng.|Don't stand in the sun for too long.|“Don't” mở đầu lời khuyên; “for too long” là quá lâu.
Hôm nay không nóng lắm.|It isn't very hot today.|“Isn't very hot” phủ định mức độ nóng nhiều.
Buổi sáng trời mát.|It's cool in the morning.|“Cool” là mát; “in the morning” chỉ buổi sáng.
Chiều nay trời ấm.|It's warm this afternoon.|“Warm” là ấm; “this afternoon” chỉ chiều nay.
Hôm qua trời lạnh.|It was cold yesterday.|“Was” là quá khứ của “is”; “yesterday” là hôm qua.
Đêm nay trời có thể lạnh.|It may be cold tonight.|Sau “may” dùng “be” nguyên mẫu; “tonight” là đêm nay.
Tôi đóng cửa sổ khi trời lạnh.|I close the window when it's cold.|“When” chỉ lúc trời lạnh; “close” là đóng.
Em tôi mặc áo len vì trời lạnh.|My younger sibling wears a sweater because it's cold.|“Because” nêu lý do mặc áo len.
Bạn thấy lạnh không?|Do you feel cold?|“Feel cold” diễn tả cảm giác lạnh của người.
Có, tay tôi lạnh.|Yes, my hands are cold.|“Hands” số nhiều nên dùng “are”.
Bạn thấy nóng không?|Do you feel hot?|“Feel hot” hỏi cảm giác nóng của người.
Không, tôi thấy dễ chịu.|No, I feel comfortable.|“Comfortable” nghĩa là dễ chịu; “feel” nói cảm giác.
Ngoài trời nóng hơn trong nhà.|It's hotter outside than inside.|“Hotter than” là nóng hơn khi so hai nơi.
Phòng này mát hơn nhà bếp.|This room is cooler than the kitchen.|“Cooler than” là mát hơn.
Buổi tối thường mát hơn buổi chiều.|Evenings are often cooler than afternoons.|“Often” chỉ thường xảy ra; “cooler than” là mát hơn.
Mùa đông có thể rất lạnh ở đây.|Winter can be very cold here.|“Can be” chỉ khả năng; “here” giới hạn nơi nói đến.
Tôi thích thời tiết ấm, không quá nóng.|I like warm weather that isn't too hot.|“That isn't too hot” bổ nghĩa cho kiểu thời tiết ấm dễ chịu.
''',
    "a1-16-04": '''
Hôm nay thời tiết thế nào?|What's the weather like today?|“What's ... like?” hỏi đặc điểm thời tiết.
Hôm nay trời nắng.|It's sunny today.|“It” là chủ ngữ giả cho thời tiết; “sunny” là nắng.
Ngoài trời có nóng không?|Is it hot outside?|Đảo “is” lên đầu để hỏi; “outside” chỉ ngoài trời.
Có, ngoài trời rất nóng.|Yes, it's very hot outside.|“Very” nhấn mạnh mức độ nóng.
Sáng nay có mưa không?|Is it raining this morning?|“Is it raining” hỏi mưa đang diễn ra.
Không, sáng nay trời khô ráo.|No, it's dry this morning.|“Dry” nghĩa là khô ráo; “this morning” chỉ sáng nay.
Trời có nhiều mây không?|Is it cloudy?|“Cloudy” nghĩa là nhiều mây.
Có, bầu trời đầy mây.|Yes, the sky is full of clouds.|“Full of” nghĩa là đầy; “clouds” là mây.
Hôm nay có gió không?|Is it windy today?|“Windy” nghĩa là có gió; “today” là hôm nay.
Có, gió khá mạnh.|Yes, it's quite windy.|“Quite” chỉ mức độ khá; “windy” là nhiều gió.
Nhiệt độ hôm nay là bao nhiêu?|What's the temperature today?|“Temperature” là nhiệt độ; “what's” hỏi thông tin.
Hôm nay là hai mươi lăm độ.|It's twenty-five degrees today.|“Degrees” là độ, ở dạng số nhiều sau con số.
Chiều nay trời có ấm không?|Will it be warm this afternoon?|“Will it be” hỏi thời tiết vào thời điểm sắp tới.
Có, chiều nay sẽ ấm hơn.|Yes, it will be warmer this afternoon.|“Warmer” là ấm hơn; “will be” nói tương lai.
Ngày mai thời tiết sẽ thế nào?|What will the weather be like tomorrow?|“Will ... be like” hỏi đặc điểm thời tiết tương lai.
Ngày mai có thể mưa.|It may rain tomorrow.|“May” diễn tả khả năng; sau nó dùng “rain” nguyên mẫu.
Bạn có xem dự báo thời tiết không?|Do you check the weather forecast?|“Weather forecast” là dự báo thời tiết; “do you” hỏi thói quen.
Có, tôi xem dự báo mỗi sáng.|Yes, I check it every morning.|“It” thay cho dự báo; “every morning” chỉ thói quen.
Thời tiết cuối tuần này có đẹp không?|Will the weather be nice this weekend?|“This weekend” chỉ cuối tuần này; “will” hỏi tương lai.
Tôi hy vọng trời nắng.|I hope it will be sunny.|“Hope” diễn tả mong muốn; “will be sunny” nói thời tiết sắp tới.
''',
    "a1-16-05": '''
Hôm nay trời lạnh, tôi sẽ mặc áo khoác.|It's cold today, so I'll wear a coat.|“So” nối thời tiết với lựa chọn trang phục; “I'll” là dự định.
Tôi cũng cần một chiếc khăn quàng cổ.|I also need a scarf.|“Also” bổ sung món đồ; “a scarf” là khăn quàng cổ.
Hãy đeo găng tay khi ra ngoài.|Wear gloves when you go outside.|“When” chỉ lúc ra ngoài; “wear gloves” là đeo găng tay.
Trời ấm nên tôi mặc áo len mỏng.|It's warm, so I wear a light sweater.|“So” chỉ kết quả; “light sweater” là áo len mỏng.
Chiếc áo khoác dày quá nóng cho hôm nay.|That thick coat is too warm for today.|“Too warm” nghĩa là giữ nhiệt quá mức; “for today” xét theo thời tiết hôm nay.
Hôm nay trời nắng, hãy đội mũ.|It's sunny today, so wear a hat.|“So” đưa ra lời khuyên từ điều kiện trời nắng.
Tôi sẽ đeo kính râm.|I'll wear sunglasses.|“Sunglasses” là kính râm, danh từ số nhiều.
Trời nóng, tôi chọn áo phông.|It's hot, so I choose a T-shirt.|“Choose” là chọn; “so” nối thời tiết và lựa chọn.
Tôi mặc quần đùi khi đi chơi ngoài trời.|I wear shorts when I play outside.|“Shorts” là quần đùi, số nhiều; “when” chỉ lúc.
Trời đang mưa, bạn có áo mưa không?|It's raining. Do you have a raincoat?|“It's raining” chỉ mưa đang diễn ra; “raincoat” là áo mưa.
Có, áo mưa ở trong cặp tôi.|Yes, my raincoat is in my bag.|“In my bag” chỉ vị trí bên trong cặp.
Tôi đi ủng khi trời mưa lớn.|I wear boots when it rains heavily.|“When it rains heavily” là khi mưa lớn.
Áo của bạn ướt rồi.|Your shirt is wet.|“Wet” nghĩa là ướt; “your shirt” là áo của bạn.
Hãy thay áo khô.|Put on a dry shirt.|“Put on” là mặc vào; “dry” là khô.
Buổi sáng trời mát nên tôi mang áo khoác nhẹ.|It's cool in the morning, so I bring a light jacket.|“Bring” là mang theo; “light jacket” là áo khoác mỏng.
Đến trưa tôi có thể cởi áo khoác.|I can take off the jacket at noon.|“Take off” là cởi ra; “at noon” là buổi trưa.
Hãy xem dự báo trước khi chọn quần áo.|Check the forecast before choosing your clothes.|“Before choosing” chỉ xem dự báo trước khi chọn đồ.
Ngày mai có gió, tôi sẽ mặc áo kín cổ.|It'll be windy tomorrow, so I'll wear a high-neck top.|“Windy” là có gió; “high-neck top” là áo kín cổ.
Tôi chọn giày thoải mái để đi bộ.|I choose comfortable shoes for walking.|“For walking” nêu mục đích; “comfortable” là thoải mái.
Quần áo phù hợp giúp tôi dễ chịu.|The right clothes help me feel comfortable.|“Help me feel” là giúp tôi cảm thấy; “right clothes” là đồ phù hợp.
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
