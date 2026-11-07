import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-08-15": '''
Hôm nay bạn thấy thế nào?|How do you feel today?|“How” hỏi tình trạng; “do” tạo câu hỏi hiện tại đơn với “you”.
Tôi hơi mệt.|I feel a little tired.|“A little” giảm mức độ của tính từ “tired”.
Bạn có nghe rõ tôi không?|Can you hear me clearly?|Sau “can” dùng “hear” nguyên mẫu; “clearly” bổ nghĩa cho việc nghe.
Có, tôi nghe rõ.|Yes, I can hear you clearly.|“Can” diễn tả khả năng nghe; “clearly” là rõ ràng.
Bạn có nhìn thấy cái bảng không?|Can you see the board?|Sau “can” dùng “see” nguyên mẫu; “the board” là cái bảng đã biết.
Có, tôi thấy cái bảng.|Yes, I can see the board.|“See” là nhìn thấy; “can” diễn tả khả năng lúc này.
Bạn thấy chữ trên bảng không?|Can you see the words on the board?|“On the board” chỉ chữ viết trên bảng; “words” số nhiều.
Tôi thấy chữ nhưng mắt hơi mỏi.|I can see the words, but my eyes are tired.|“But” nối hai ý đối lập; “eyes” số nhiều đi với “are”.
Bạn có muốn ngồi gần hơn không?|Do you want to sit closer?|“Want to + động từ nguyên mẫu” hỏi mong muốn; “closer” là gần hơn.
Có, tôi muốn ngồi gần bảng.|Yes, I want to sit near the board.|“Near” chỉ vị trí gần; “want to sit” là muốn ngồi.
Bạn có ngửi thấy mùi hoa không?|Can you smell the flowers?|Sau “can” dùng “smell” nguyên mẫu; “the flowers” là những bông hoa đã biết.
Có, hoa có mùi thơm.|Yes, the flowers smell nice.|“Flowers” số nhiều nên động từ “smell” không thêm “s”.
Bạn có muốn uống nước không?|Would you like some water?|“Would you like” là lời mời lịch sự; “some water” là một ít nước.
Cảm ơn, tôi hơi khát.|Thanks, I'm a little thirsty.|“A little” giảm mức độ của tính từ “thirsty”.
Nước có vị lạnh dễ chịu.|The water tastes cool and fresh.|“Tastes” đi với “the water” số ít; “cool and fresh” mô tả cảm giác khi uống.
Bạn có khỏe hơn không?|Do you feel better?|“Better” là dạng so sánh hơn, hỏi tình trạng đã cải thiện chưa.
Có, tôi thấy khỏe hơn rồi.|Yes, I feel better now.|“Now” chỉ tình trạng hiện tại; “feel better” là thấy khỏe hơn.
Chúng ta nghỉ một chút nhé.|Let's take a short break.|“Let's + động từ nguyên mẫu” đề nghị cùng nghỉ.
Được, sau đó chúng ta học tiếp.|Okay, then we can study again.|“Then” nêu hành động tiếp theo; sau “can” dùng “study”.
Cảm ơn bạn đã hỏi thăm.|Thank you for asking.|Sau giới từ “for”, động từ “ask” dùng dạng “-ing”.
''',
    "a1-09-01": '''
Đây là một chiếc áo phông.|This is a T-shirt.|“A T-shirt” là một chiếc áo phông; “this is” dùng để giới thiệu đồ vật.
Tôi mặc áo sơ mi đi học.|I wear a shirt to school.|“Wear” ở hiện tại đơn diễn tả thói quen; “to school” nêu nơi đến.
Đây là một chiếc áo khoác.|This is a jacket.|“A jacket” là một chiếc áo khoác; danh từ số ít dùng “a”.
Tôi có một chiếc áo len.|I have a sweater.|“A sweater” là một áo len; “have” diễn tả sở hữu.
Tôi mặc quần dài.|I wear trousers.|“Trousers” luôn ở dạng số nhiều khi chỉ quần dài.
Bạn ấy mặc quần bò.|She wears jeans.|“Jeans” là danh từ số nhiều; “she” làm “wear” thêm “s”.
Tôi có một chiếc quần soóc.|I have a pair of shorts.|“A pair of shorts” dùng để đếm một chiếc quần soóc.
Cô ấy mặc một chiếc váy liền.|She wears a dress.|“Dress” là váy liền; danh từ số ít cần mạo từ “a”.
Đây là một chiếc chân váy.|This is a skirt.|“Skirt” là chân váy; “a” đứng trước danh từ số ít.
Tôi đi giày thể thao.|I wear trainers.|“Trainers” là giày thể thao trong cách dùng Anh-Anh, thường ở dạng số nhiều.
Anh ấy đi một đôi giày da.|He wears a pair of leather shoes.|“A pair of” dùng để nói một đôi giày; “leather” mô tả chất liệu.
Tôi đi tất.|I wear socks.|“Socks” số nhiều vì nói đến hai chiếc tất.
Tôi đội mũ khi ra ngoài.|I wear a hat when I go out.|“Wear a hat” là đội mũ; “when” nêu thời điểm.
Bạn ấy đeo khăn quàng.|She wears a scarf.|“A scarf” là một khăn quàng; “she” dùng “wears”.
Tôi đeo găng tay.|I wear gloves.|“Gloves” là găng tay ở dạng số nhiều khi nói về hai chiếc.
Đây là áo mưa của tôi.|This is my raincoat.|“My” chỉ sở hữu; “raincoat” là áo mưa.
Tôi có một chiếc thắt lưng.|I have a belt.|“A belt” là một chiếc thắt lưng; danh từ số ít cần “a”.
Anh ấy đeo một chiếc cà vạt.|He wears a tie.|“Tie” là cà vạt; “he” làm “wear” thêm “s”.
Tôi mặc đồ ngủ vào ban đêm.|I wear pajamas at night.|“Pajamas” thường dùng ở dạng số nhiều; “at night” là vào ban đêm.
Hãy cất quần áo vào tủ.|Put your clothes in the wardrobe.|“Clothes” là quần áo; “in” chỉ vị trí bên trong tủ.
''',
    "a1-09-02": '''
Áo phông của tôi màu trắng.|My T-shirt is white.|“My T-shirt” số ít đi với “is”; “white” là tính từ màu.
Áo sơ mi của bạn màu xanh dương.|Your shirt is blue.|“Your shirt” là chủ ngữ số ít; “blue” đứng sau “is”.
Áo khoác của anh ấy màu đen.|His jacket is black.|“His” chỉ sở hữu của người nam; “black” là màu đen.
Áo len của cô ấy màu đỏ.|Her sweater is red.|“Her” chỉ sở hữu của người nữ; “red” là tính từ.
Quần dài của tôi màu xám.|My trousers are grey.|“Trousers” là danh từ số nhiều nên dùng “are”.
Quần bò của bạn ấy màu xanh đậm.|Her jeans are dark blue.|“Jeans” là số nhiều nên đi với “are”; “dark blue” là xanh đậm.
Quần soóc của tôi màu nâu.|My shorts are brown.|“Shorts” số nhiều nên dùng “are”; “brown” là màu nâu.
Váy liền của Mai màu hồng.|Mai's dress is pink.|“Mai's” là sở hữu cách; “dress” số ít dùng “is”.
Chân váy của Lan màu tím.|Lan's skirt is purple.|Dấu “'s” chỉ chân váy của Lan; “purple” là màu tím.
Giày thể thao của tôi màu trắng.|My trainers are white.|“Trainers” là số nhiều nên đi với “are”.
Đôi giày kia màu đen.|Those shoes are black.|“Those” chỉ nhiều đồ vật ở xa; “shoes” số nhiều dùng “are”.
Tất của tôi màu vàng.|My socks are yellow.|“Socks” là số nhiều nên dùng “are”.
Mũ của bố tôi màu xanh lá.|My father's hat is green.|“Father's” là sở hữu cách; “hat” số ít dùng “is”.
Khăn quàng của mẹ tôi màu cam.|My mother's scarf is orange.|“Mother's” chỉ sở hữu; “orange” là tính từ màu sắc.
Găng tay của bạn màu gì?|What color are your gloves?|“Gloves” số nhiều nên câu hỏi với “be” dùng “are”.
Găng tay của tôi màu đen.|My gloves are black.|“Gloves” số nhiều đi với “are”; “black” là tính từ màu.
Áo mưa của tôi màu vàng.|My raincoat is yellow.|“Raincoat” số ít nên đi với “is”.
Bạn thích chiếc áo màu nào?|Which color shirt do you like?|“Which color” hỏi chọn một màu; “do” tạo câu hỏi với “you”.
Tôi thích áo màu xanh lá.|I like the green shirt.|“Green” đứng trước danh từ “shirt”; “the” chỉ áo cụ thể.
Hai chiếc áo này khác màu.|These two shirts are different colors.|“These two shirts” số nhiều nên dùng “are”; “different colors” là khác màu.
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
