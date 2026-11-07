import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-08-03": '''
Tôi cao.|I am tall.|“Tall” là tính từ đứng sau động từ “am” để mô tả chiều cao.
Bạn ấy thấp.|She is short.|“Short” có thể chỉ chiều cao thấp; “she” đi với “is”.
Anh trai tôi cao hơn tôi.|My older brother is taller than me.|“Taller than” là dạng so sánh hơn về chiều cao.
Em gái tôi thấp hơn tôi.|My younger sister is shorter than me.|“Shorter than” diễn tả thấp hơn người khác.
Bố tôi rất cao.|My father is very tall.|“Very” đứng trước tính từ “tall” để tăng mức độ.
Mẹ tôi không cao lắm.|My mother isn't very tall.|“Isn't” là “is not”; “very” bổ nghĩa cho “tall”.
Bạn cao bao nhiêu?|How tall are you?|“How tall” hỏi chiều cao; “are” đứng trước chủ ngữ “you”.
Tôi cao một mét sáu mươi.|I am 1.60 meters tall.|Mẫu “be + số đo + meters tall” dùng để nói chiều cao; 1.60 m là một mét sáu mươi.
Tôi cao một mét bảy mươi.|I am 1.70 meters tall.|“Meters tall” đứng sau số đo chiều cao; 1.70 m là một mét bảy mươi.
Bạn ấy cao một mét năm mươi lăm.|She is 1.55 meters tall.|“She” đi với “is”; 1.55 m là một mét năm mươi lăm.
Anh ấy cao một trăm tám mươi xăng-ti-mét.|He is one hundred and eighty centimeters tall.|“Centimeters tall” nói số đo chiều cao; “he” đi với “is”.
Em bé này còn nhỏ.|This baby is still small.|“Still” diễn tả tình trạng tiếp tục; “small” nói kích thước cơ thể.
Hai bạn đó cao bằng nhau.|Those two friends are the same height.|“The same height” nghĩa là bằng chiều cao; chủ ngữ số nhiều dùng “are”.
Tôi và Lan cao gần bằng nhau.|Lan and I are almost the same height.|“Almost” nghĩa là gần như; hai người tạo chủ ngữ số nhiều nên dùng “are”.
Nam cao nhất trong lớp.|Nam is the tallest in the class.|“The tallest” là dạng so sánh nhất của “tall”.
Mai là người thấp nhất trong nhóm.|Mai is the shortest in the group.|“The shortest” là so sánh nhất của “short” trong một nhóm.
Tôi cao hơn so với năm ngoái.|I am taller than I was last year.|“Taller than” so sánh chiều cao hiện tại với chiều cao của chính mình năm ngoái.
Bạn ấy đang lớn lên.|She is growing.|Hiện tại tiếp diễn “is growing” diễn tả quá trình đang thay đổi.
Chiều cao của tôi là một mét sáu mươi lăm.|My height is 1.65 meters.|“My height” số ít đi với “is”; “meters” là đơn vị của số đo 1.65.
Hãy ghi chiều cao của bạn.|Write down your height.|“Write down” nghĩa là ghi lại; câu mệnh lệnh bắt đầu bằng động từ.
''',
    "a1-08-04": '''
Tóc của tôi màu đen.|My hair is black.|“Hair” thường là danh từ không đếm được khi nói chung nên dùng “is”.
Tóc của bạn ấy màu nâu.|Her hair is brown.|“Her” chỉ tóc của bạn nữ; “brown” là tính từ màu sắc.
Bạn ấy có tóc dài.|She has long hair.|“She” đi với “has”; “long” đứng trước danh từ “hair”.
Bạn ấy có tóc ngắn.|He has short hair.|“He” đi với “has”; “short” mô tả độ dài tóc.
Tóc bạn ấy xoăn.|Her hair is curly.|“Curly” là tính từ chỉ tóc xoăn, đứng sau “is”.
Tóc bạn ấy thẳng.|His hair is straight.|“Straight” là tính từ chỉ tóc thẳng; “hair” đi với “is”.
Bạn ấy có mái tóc vàng.|She has blonde hair.|“Blonde” mô tả màu tóc vàng; “hair” không thêm “s”.
Tôi có mắt nâu.|I have brown eyes.|“Eyes” số nhiều vì nói về đôi mắt; “brown” đứng trước danh từ.
Bạn ấy có mắt xanh dương.|He has blue eyes.|“He” dùng “has”; “eyes” là danh từ số nhiều.
Mắt của bạn ấy màu xanh lá.|Her eyes are green.|“Eyes” số nhiều đi với “are”; “green” đứng sau động từ.
Mắt của tôi màu nâu sẫm.|My eyes are dark brown.|“Dark brown” là nâu sẫm; “eyes” số nhiều nên dùng “are”.
Bạn có tóc màu gì?|What color is your hair?|“What color” hỏi màu; “hair” là chủ ngữ số ít về ngữ pháp.
Tóc tôi màu nâu sẫm.|My hair is dark brown.|“Dark” đứng trước “brown” để chỉ sắc nâu đậm.
Mắt bạn màu gì?|What color are your eyes?|“Eyes” số nhiều nên câu hỏi với “be” dùng “are”.
Mắt tôi màu nâu nhạt.|My eyes are light brown.|“Light brown” là nâu nhạt; “eyes” đi với “are”.
Tóc bạn ấy dài hơn tóc tôi.|Her hair is longer than mine.|“Longer than” là so sánh hơn; “mine” thay cho “my hair”.
Tóc tôi ngắn hơn tóc bạn ấy.|My hair is shorter than hers.|“Hers” thay cho “her hair”; “shorter than” là ngắn hơn.
Hai anh em có cùng màu mắt.|The two brothers have the same eye color.|“The same eye color” nghĩa là cùng màu mắt; chủ ngữ số nhiều dùng “have”.
Bạn ấy có tóc nâu và mắt xanh.|She has brown hair and blue eyes.|“And” nối hai đặc điểm; “hair” không đếm được, “eyes” số nhiều.
Tôi dễ nhận ra bạn ấy nhờ mái tóc đỏ.|I recognize her by her red hair.|“By” nêu đặc điểm giúp nhận ra; “red” đứng trước “hair”.
''',
    "a1-08-05": '''
Bạn bị đau ở đâu?|Where does it hurt?|“Where” hỏi vị trí đau; “it hurts” là cách nói tự nhiên khi hỏi triệu chứng.
Tôi đau đầu.|My head hurts.|“My head” số ít nên động từ “hurt” thêm “s”.
Bạn có đau bụng không?|Does your stomach hurt?|“Your stomach” số ít nên câu hỏi hiện tại đơn dùng “does”.
Có, bụng tôi đau.|Yes, my stomach hurts.|“Hurts” đi với chủ ngữ số ít “my stomach”.
Chân bạn có đau không?|Does your leg hurt?|Sau “does” dùng động từ nguyên mẫu “hurt”.
Chân trái tôi đau.|My left leg hurts.|“Left” đứng trước “leg”; “leg” số ít làm “hurt” thêm “s”.
Tay bạn có đau không?|Does your arm hurt?|“Your arm” số ít nên câu hỏi dùng “does”.
Cánh tay phải tôi đau.|My right arm hurts.|“Right” chỉ bên phải; “arm” số ít dùng “hurts”.
Bạn ấy bị đau lưng.|Her back hurts.|“Her back” là chủ ngữ số ít nên dùng “hurts”.
Mắt bạn có đau không?|Do your eyes hurt?|“Eyes” số nhiều nên câu hỏi hiện tại đơn dùng “do”.
Mắt tôi hơi đau.|My eyes hurt a little.|“Eyes” số nhiều nên dùng “hurt” không thêm “s”; “a little” giảm mức độ.
Tai bên nào bị đau?|Which ear hurts?|“Which ear” hỏi chọn một bên tai; chủ ngữ số ít dùng “hurts”.
Tai trái tôi đau.|My left ear hurts.|“Left” đứng trước “ear”; “ear” số ít làm “hurt” thêm “s”.
Đầu gối của bạn có đau không?|Does your knee hurt?|“Your knee” số ít nên câu hỏi dùng “does”; sau đó là “hurt”.
Đầu gối phải tôi đau.|My right knee hurts.|“Right knee” là đầu gối phải; chủ ngữ số ít dùng “hurts”.
Cơn đau bắt đầu khi nào?|When did the pain start?|“Did” hỏi sự kiện đã xảy ra; sau “did” dùng “start” nguyên mẫu.
Nó bắt đầu sáng nay.|It started this morning.|“Started” là quá khứ của “start”; “this morning” chỉ sáng nay.
Bạn có thể chỉ chỗ đau không?|Can you point to where it hurts?|Sau “can” dùng “point”; “where it hurts” là chỗ bị đau.
Tôi đau ở đây.|It hurts here.|“It hurts” là cách nói tự nhiên về cơn đau; “here” chỉ vị trí.
Tôi muốn nói với cô giáo.|I want to tell the teacher.|“Want to + động từ nguyên mẫu” diễn tả mong muốn; “tell” là nói cho ai biết.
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
