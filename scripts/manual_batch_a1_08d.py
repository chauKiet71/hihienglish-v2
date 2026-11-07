import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-08-09": '''
Tôi nhìn bằng mắt.|I see with my eyes.|“With my eyes” nêu bộ phận dùng để nhìn; “eyes” là số nhiều.
Tôi nghe bằng tai.|I hear with my ears.|“With my ears” nêu bộ phận dùng để nghe; “ears” số nhiều.
Tôi ngửi bằng mũi.|I smell with my nose.|“With my nose” nêu bộ phận dùng để ngửi.
Tôi nếm bằng lưỡi.|I taste with my tongue.|“With my tongue” nêu bộ phận dùng để nếm.
Tôi cảm nhận bằng da.|I feel things with my skin.|“With my skin” nêu bộ phận cảm nhận; “things” là các vật nói chung.
Tôi nhìn thấy một con mèo.|I see a cat.|“See” dùng cho điều nhìn thấy; “a cat” là một con mèo.
Tôi nghe thấy tiếng chuông.|I hear a bell.|“Hear” dùng cho âm thanh; “a bell” là một chiếc chuông.
Tôi ngửi thấy mùi hoa.|I smell flowers.|“Smell” là ngửi; “flowers” chỉ hoa nói chung.
Tôi nếm vị ngọt.|I taste something sweet.|“Something sweet” là thứ có vị ngọt; tính từ đứng sau “something”.
Tôi chạm vào chiếc bàn.|I touch the table.|“Touch” nghĩa là chạm; “the table” là cái bàn cụ thể.
Bức tranh trông đẹp.|The picture looks beautiful.|“Looks” đi với chủ ngữ số ít; “beautiful” mô tả điều mắt nhìn thấy.
Âm nhạc nghe hay.|The music sounds good.|“Sounds” đi với “the music” số ít; “good” mô tả âm nghe được.
Món súp có mùi thơm.|The soup smells good.|“Smells” đi với “the soup” số ít; “good” mô tả mùi.
Quả táo có vị ngọt.|The apple tastes sweet.|“Tastes” đi với “the apple” số ít; “sweet” chỉ vị.
Chiếc chăn sờ vào thấy mềm.|The blanket feels soft.|“Feels” đi với “the blanket” số ít; “soft” chỉ cảm giác khi chạm.
Bạn nhìn thấy màu gì?|What color do you see?|“What color” hỏi màu nhìn thấy; “do” tạo câu hỏi với “you”.
Bạn nghe thấy âm thanh gì?|What sound do you hear?|“What sound” hỏi âm nghe được; “hear” là động từ cảm giác.
Bạn ngửi thấy mùi gì?|What do you smell?|“Do” tạo câu hỏi hiện tại đơn với “you”; “smell” là ngửi thấy.
Bạn nếm thấy vị gì?|What can you taste?|Sau “can” dùng động từ nguyên mẫu “taste”.
Chiếc áo này sờ vào thấy thế nào?|How does this shirt feel?|“How” hỏi cảm giác; “does” dùng với chủ ngữ số ít “this shirt”.
''',
    "a1-08-10": '''
Hôm nay tôi khỏe.|I feel well today.|“Feel well” diễn tả tình trạng khỏe; “today” chỉ hôm nay.
Bạn có khỏe không?|Are you feeling well?|Hiện tại tiếp diễn “are ... feeling” hỏi cảm giác lúc này.
Có, tôi khỏe.|Yes, I feel fine.|“Feel fine” là cách nói tự nhiên khi cảm thấy ổn.
Hôm nay tôi hơi mệt.|I'm a little tired today.|“A little” giảm mức độ của tính từ “tired”.
Bạn ấy rất mệt.|She is very tired.|“Very” đứng trước “tired” để tăng mức độ.
Tôi buồn ngủ.|I'm sleepy.|“Sleepy” là tính từ diễn tả buồn ngủ, đứng sau “am”.
Tôi cần nghỉ một chút.|I need a short break.|“Need” diễn tả nhu cầu; “a short break” là một quãng nghỉ ngắn.
Tôi đã ngủ ngon đêm qua.|I slept well last night.|“Slept” là quá khứ của “sleep”; “well” bổ nghĩa cho việc ngủ.
Bây giờ tôi thấy khỏe hơn.|I feel better now.|“Better” là dạng so sánh hơn của “well” khi nói tình trạng.
Bạn ấy trông không khỏe.|He doesn't look well.|“Doesn't” phủ định hiện tại đơn với “he”; sau đó dùng “look”.
Tôi thấy hơi yếu.|I feel a little weak.|“A little” đứng trước tính từ “weak” để chỉ mức độ nhẹ.
Tôi có đủ sức để đi bộ.|I have enough energy to walk.|“Enough energy” là đủ năng lượng; “to walk” nêu hoạt động.
Hôm nay tôi không có nhiều sức.|I don't have much energy today.|“Don't have” phủ định hiện tại đơn với “I”; “much” đi với “energy”.
Bạn có cần ngồi xuống không?|Do you need to sit down?|“Need to + động từ nguyên mẫu” nêu việc cần làm; câu hỏi với “you” dùng “do”.
Có, tôi muốn ngồi một lát.|Yes, I want to sit for a while.|“For a while” chỉ một khoảng ngắn; “want to” nêu mong muốn.
Tôi đã sẵn sàng học tiếp.|I'm ready to study again.|“Ready to + động từ nguyên mẫu” là sẵn sàng làm việc gì.
Bạn ấy cảm thấy vui và khỏe.|She feels happy and healthy.|“Feels” đi với chủ ngữ số ít; “and” nối hai tính từ chỉ trạng thái.
Tôi thường thấy khỏe vào buổi sáng.|I usually feel well in the morning.|“Usually” chỉ thói quen; “in the morning” chỉ buổi sáng.
Buổi chiều tôi dễ mệt.|I get tired in the afternoon.|“Get tired” diễn tả trở nên mệt; “in” dùng với buổi chiều.
Tôi sẽ nghỉ ngơi tối nay.|I'll rest tonight.|“I'll” là “I will”; “tonight” chỉ tối nay.
''',
    "a1-08-11": '''
Tôi nghe thấy từ “head”.|I hear the word “head”.|“Hear” dùng cho từ nghe được; “head” là đầu.
Người nói đang chỉ vào đầu.|The speaker is pointing to her head.|“Is pointing to” mô tả hành động đang diễn ra; “her” chỉ người nữ.
Tôi nghe thấy từ “hand”.|I hear the word “hand”.|“Hand” là bàn tay; “the word” chỉ từ vừa nghe.
Bạn ấy giơ tay phải.|He raises his right hand.|“He” làm “raise” thêm “s”; “right” đứng trước “hand”.
Tôi nghe thấy từ “leg”.|I hear the word “leg”.|“Leg” là chân; “hear” nhấn mạnh âm được nghe.
Bạn ấy đang chạm vào chân trái.|She is touching her left leg.|Hiện tại tiếp diễn “is touching” diễn tả hành động lúc này.
Người nói nhắc đến mắt.|The speaker mentions the eyes.|“Mentions” đi với chủ ngữ số ít; “eyes” là số nhiều.
Mắt bạn ấy màu nâu.|His eyes are brown.|“Eyes” số nhiều nên dùng “are”; “brown” chỉ màu mắt.
Người nói nhắc đến tóc.|The speaker mentions hair.|“Hair” khi nói chung thường không đếm được và không thêm “s”.
Tóc bạn ấy dài.|Her hair is long.|“Hair” là chủ ngữ số ít về ngữ pháp nên dùng “is”.
Tôi nghe thấy từ “nose”.|I hear the word “nose”.|“Nose” là mũi; tên từ được đặt trong dấu ngoặc kép.
Mũi bạn ấy nhỏ.|His nose is small.|“His nose” số ít đi với “is”; “small” là tính từ.
Tôi nghe thấy từ “mouth”.|I hear the word “mouth”.|“Mouth” là miệng; “the word” nêu từ được nghe.
Bạn ấy đang mỉm cười.|She is smiling.|“Is smiling” là hiện tại tiếp diễn mô tả nét mặt lúc này.
Người nói mô tả khuôn mặt ai?|Whose face does the speaker describe?|“Whose” hỏi sở hữu; “does” dùng với “the speaker” số ít.
Người nói mô tả khuôn mặt của Lan.|The speaker describes Lan's face.|“Describes” đi với chủ ngữ số ít; “Lan's” là sở hữu cách.
Lan có khuôn mặt tròn.|Lan has a round face.|“Has” đi với tên riêng số ít; “round” đứng trước “face”.
Lan có tóc ngắn.|Lan has short hair.|“Short” đứng trước “hair”; “hair” không đếm được khi nói chung.
Lan đeo kính không?|Does Lan wear glasses?|“Does” tạo câu hỏi với tên riêng số ít; sau đó dùng “wear”.
Có, Lan đeo kính.|Yes, Lan wears glasses.|“Wears” đi với tên riêng số ít; “glasses” là kính đeo mắt.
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
