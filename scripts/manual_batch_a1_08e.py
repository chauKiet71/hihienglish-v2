import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-08-12": '''
Trong ảnh có hai bạn.|There are two friends in the photo.|“There are” dùng với hai người; “in the photo” nêu bối cảnh.
Bạn bên trái là Nam.|The person on the left is Nam.|“On the left” xác định vị trí; “the person” số ít dùng “is”.
Nam cao một mét sáu mươi.|Nam is 1.60 meters tall.|Mẫu “be + số đo + meters tall” diễn tả chiều cao.
Nam có tóc ngắn.|Nam has short hair.|Tên riêng số ít dùng “has”; “short” đứng trước “hair”.
Tóc Nam màu đen.|Nam's hair is black.|Dấu “'s” chỉ tóc của Nam; “hair” không đếm được nên dùng “is”.
Mắt Nam màu nâu.|Nam's eyes are brown.|“Eyes” số nhiều nên dùng “are”; “Nam's” là sở hữu cách.
Bạn bên phải là Linh.|The person on the right is Linh.|“On the right” xác định người bên phải.
Linh cao một mét năm mươi lăm.|Linh is 1.55 meters tall.|“Meters tall” đứng sau số đo chiều cao; Linh đi với “is”.
Linh thấp hơn Nam.|Linh is shorter than Nam.|“Shorter than” là so sánh hơn về chiều cao.
Linh có tóc dài.|Linh has long hair.|“Has” đi với chủ ngữ số ít; “long” mô tả tóc.
Tóc Linh màu nâu.|Linh's hair is brown.|“Linh's” là sở hữu cách; “hair” đi với “is”.
Mắt Linh màu xanh.|Linh's eyes are blue.|“Eyes” số nhiều đi với “are”; “blue” là xanh dương.
Ai cao hơn?|Who is taller?|“Who” hỏi người; “taller” là dạng so sánh hơn.
Nam cao hơn.|Nam is taller.|“Taller” đủ nghĩa khi hai người so sánh đã được nêu.
Ai có tóc dài?|Who has long hair?|“Who has” hỏi người có đặc điểm; “long hair” là tóc dài.
Linh là người có mái tóc dài.|Linh is the one with long hair.|“The one with” xác định người qua đặc điểm; “long hair” là tóc dài.
Ai có mắt nâu?|Who has brown eyes?|“Brown” đứng trước “eyes”; “who” hỏi người.
Nam có mắt nâu.|Nam has brown eyes.|“Has” đi với tên riêng số ít; “eyes” số nhiều.
Hai bạn có cùng màu tóc không?|Do they have the same hair color?|“Do” dùng với “they”; “the same” nghĩa là giống nhau.
Không, tóc hai bạn khác màu.|No, they have different hair colors.|“They” chỉ hai bạn; “different hair colors” nói màu tóc khác nhau.
''',
    "a1-08-13": '''
Bạn bị đau ở đâu?|Where does it hurt?|“Where” hỏi vị trí đau; “it hurts” là cách hỏi tự nhiên.
Tôi bị đau chân trái.|My left leg hurts.|“Left” đứng trước “leg”; chủ ngữ số ít làm “hurt” thêm “s”.
Chân bạn đau từ khi nào?|When did your leg start hurting?|“Did” hỏi thời điểm bắt đầu; sau “did” dùng “start”.
Nó bắt đầu đau sáng nay.|It started hurting this morning.|“Started” là quá khứ của “start”; “hurting” nêu cảm giác đau.
Bạn có thể chỉ chỗ đau không?|Can you point to the sore spot?|Sau “can” dùng “point”; “the sore spot” là chỗ đau.
Nó đau ở đầu gối.|It hurts at the knee.|“At the knee” chỉ vị trí đau; “it” thay cho chân.
Bạn có thể đứng lên không?|Can you stand up?|Sau “can” dùng động từ nguyên mẫu “stand”.
Có, tôi đứng được.|Yes, I can stand.|“Can” diễn tả khả năng; sau “can” dùng “stand”.
Hãy bước chậm một bước.|Take one slow step.|“Slow” là tính từ đứng trước “step”; câu mệnh lệnh bắt đầu bằng “Take”.
Tôi có thể bước được.|I can take a step.|Sau “can” dùng “take” nguyên mẫu; “a step” là một bước.
Hãy ngồi xuống ghế.|Sit down on the chair.|“Sit down” là ngồi xuống; “on” nêu vị trí ghế.
Tôi sẽ ngồi một lát.|I'll sit for a while.|“I'll” là “I will”; “for a while” là trong một lát.
Tay bạn có đau không?|Does your arm hurt?|“Your arm” số ít nên câu hỏi dùng “does”; sau đó dùng “hurt”.
Không, tay tôi không đau.|No, my arm doesn't hurt.|“Doesn't hurt” phủ định hiện tại đơn với “my arm” số ít.
Bạn có thể giơ tay phải không?|Can you raise your right hand?|Sau “can” dùng “raise” nguyên mẫu; “right” chỉ bên phải.
Có, tôi có thể giơ tay phải.|Yes, I can raise my right hand.|“Can” diễn tả khả năng; sau nó dùng động từ nguyên mẫu.
Bạn muốn báo cho cô giáo không?|Do you want to tell the teacher?|“Want to + động từ nguyên mẫu” hỏi mong muốn; “do” đi với “you”.
Có, tôi muốn nói với cô.|Yes, I want to tell her.|“Her” thay cho cô giáo đã nhắc; “want to” nêu mong muốn.
Tôi sẽ đi cùng bạn.|I'll go with you.|“I'll” là “I will”; “with you” là cùng bạn.
Cảm ơn bạn đã giúp tôi.|Thank you for helping me.|Sau giới từ “for”, động từ “help” dùng dạng “-ing”.
''',
    "a1-08-14": '''
Đây là bạn tôi, Hoa.|This is my friend Hoa.|“This is” dùng để giới thiệu người; “my friend” nêu quan hệ.
Hoa đứng bên trái tôi.|Hoa is standing to my left.|“To my left” chỉ vị trí bên trái của người nói.
Tôi đứng bên phải Hoa.|I am standing to Hoa's right.|“Hoa's” là sở hữu cách trong cụm chỉ bên phải của Hoa.
Hoa đang giơ tay trái.|Hoa is raising her left hand.|“Is raising” mô tả hành động đang diễn ra; “her” chỉ tay của Hoa.
Tay phải của Hoa ở bên cạnh người.|Hoa's right hand is by her side.|“Hoa's” chỉ sở hữu; “by her side” là ở cạnh người.
Hoa có tóc dài.|Hoa has long hair.|Tên riêng số ít dùng “has”; “long” đứng trước “hair”.
Tóc Hoa màu đen.|Hoa's hair is black.|“Hair” khi nói chung về mái tóc thường đi với “is”.
Mắt Hoa màu nâu.|Hoa's eyes are brown.|“Eyes” là số nhiều nên dùng “are”.
Hoa có khuôn mặt tròn.|Hoa has a round face.|“Round” đứng trước “face” để mô tả hình dạng.
Hoa đang mặc áo màu vàng.|Hoa is wearing a yellow shirt.|“Is wearing” mô tả trang phục lúc này; “yellow” đứng trước “shirt”.
Tôi cao hơn Hoa một chút.|I am a little taller than Hoa.|“A little” giảm mức độ so sánh; “taller than” là cao hơn.
Hoa thấp hơn tôi một chút.|Hoa is a little shorter than me.|“Shorter than” là thấp hơn; “a little” là một chút.
Chúng tôi đều có tóc đen.|We both have black hair.|“Both” chỉ cả hai; “we” dùng “have”.
Tôi có mắt nâu như Hoa.|I have brown eyes like Hoa.|“Like Hoa” nghĩa là giống Hoa; “eyes” số nhiều.
Tay trái tôi đang cầm sách.|I am holding a book in my left hand.|“Am holding” mô tả hành động lúc này; “in my left hand” nêu tay cầm.
Tay phải tôi đang cầm bút.|I am holding a pen in my right hand.|“Am holding” là hiện tại tiếp diễn; “right” chỉ bên phải.
Hoa cười với tôi.|Hoa smiles at me.|“Smiles at” nghĩa là mỉm cười với ai; tên riêng số ít làm động từ thêm “s”.
Tôi cũng cười với bạn ấy.|I smile at her too.|“Her” là tân ngữ chỉ Hoa; “too” nghĩa là cũng.
Hãy nhìn vào người bên trái.|Look at the person on the left.|“Look at” là nhìn vào; “on the left” xác định người.
Người đó là Hoa.|That person is Hoa.|“That person” số ít đi với “is”; tên riêng viết hoa.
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
