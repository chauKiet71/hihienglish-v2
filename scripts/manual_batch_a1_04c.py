import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-04-06": '''
Gia đình tôi nhỏ.|My family is small.|“My family” được xem là một đơn vị nên đi với “is”; “small” mô tả quy mô.
Nhà tôi có ba người.|There are three people in my family.|“There are” giới thiệu ba người; “people” là danh từ số nhiều.
Gia đình tôi gồm bố, mẹ và tôi.|My family includes my father, my mother, and me.|“Includes” đi với chủ ngữ số ít “my family”; “me” dùng ở cuối danh sách sau động từ.
Tôi là con một.|I'm an only child.|“An only child” là cụm chỉ con một; “an” đứng trước âm nguyên âm đầu.
Tôi sống cùng bố mẹ.|I live with my parents.|“Live with” nghĩa là sống cùng; “parents” chỉ bố mẹ.
Chúng tôi sống trong một căn hộ.|We live in an apartment.|“In” chỉ nơi cư trú; “an” dùng trước âm nguyên âm của “apartment”.
Căn hộ của chúng tôi có ba phòng ngủ.|Our apartment has three bedrooms.|“Our apartment” số ít nên dùng “has”; “bedrooms” số nhiều sau “three”.
Bố tôi là giáo viên.|My father is a teacher.|Danh từ nghề nghiệp số ít “teacher” cần mạo từ “a”.
Mẹ tôi là y tá.|My mother is a nurse.|“My mother” đi với “is”; “a nurse” là một người làm nghề y tá.
Tôi là học sinh.|I'm a student.|“I'm” là “I am”; “student” số ít cần mạo từ “a”.
Chúng tôi ăn tối cùng nhau.|We have dinner together.|“Have dinner” là cách nói tự nhiên về việc ăn tối; “together” nghĩa là cùng nhau.
Bố tôi thường nấu ăn.|My father often cooks.|“Often” chỉ tần suất; chủ ngữ số ít làm “cook” thêm “s”.
Mẹ tôi thích trồng cây.|My mother likes gardening.|“Likes” đi với “my mother”; “gardening” là hoạt động làm vườn.
Tôi giúp bố mẹ dọn bàn.|I help my parents set the table.|Sau “help + người” có thể dùng động từ nguyên mẫu “set”.
Chúng tôi xem phim vào thứ Bảy.|We watch films on Saturday.|“On” dùng trước thứ trong tuần; “films” là nhiều bộ phim nói chung.
Chúng tôi có một con mèo.|We have a cat.|“A cat” là danh từ đếm được số ít nên dùng “a”.
Con mèo cũng sống cùng chúng tôi.|The cat lives with us too.|“The cat” số ít làm “live” thêm “s”; “too” nghĩa là cũng.
Mỗi người đều có phòng riêng.|Everyone has their own room.|“Everyone” là chủ ngữ số ít nên dùng “has”; “their” có thể chỉ từng người không nêu giới.
Tôi thích ngôi nhà nhỏ của mình.|I like our small home.|“Small” đứng trước danh từ “home”; “our” chỉ nhà chung của gia đình.
Chúng tôi rất thân thiết.|We are very close.|“We” đi với “are”; “close” là tính từ diễn tả quan hệ thân thiết.
''',
    "a1-04-07": '''
Đây là ông của tôi.|This is my grandfather.|“This is” dùng để giới thiệu người ở gần; “grandfather” là ông.
Tên ông tôi là Bình.|My grandfather's name is Binh.|Dấu sở hữu “'s” sau “grandfather” chỉ tên của ông.
Ông tôi bảy mươi tuổi.|My grandfather is seventy years old.|Mẫu “be + số tuổi + years old” dùng để nói tuổi.
Ông tôi sống ở Huế.|My grandfather lives in Hue.|“Lives” đi với chủ ngữ số ít; “in” dùng trước tên thành phố.
Ông tôi thích đọc báo.|My grandfather likes reading newspapers.|Sau “likes” có thể dùng động từ dạng “-ing” để nói sở thích.
Đây là bà của tôi.|This is my grandmother.|“Grandmother” nghĩa là bà; “this is” giới thiệu người đang có mặt.
Tên bà tôi là Lan.|My grandmother's name is Lan.|“Grandmother's name” là sở hữu cách; chủ ngữ số ít dùng “is”.
Bà tôi sáu mươi tám tuổi.|My grandmother is sixty-eight years old.|Số ghép “sixty-eight” dùng dấu gạch nối.
Bà tôi sống cùng ông.|My grandmother lives with my grandfather.|“Live with” nghĩa là sống cùng; chủ ngữ số ít làm “live” thêm “s”.
Bà tôi thích nấu ăn.|My grandmother likes cooking.|“Cooking” sau “likes” chỉ hoạt động yêu thích.
Đây là ông bà tôi.|These are my grandparents.|“Grandparents” số nhiều nên dùng “these are” khi giới thiệu hai người.
Ông bà tôi rất tốt bụng.|My grandparents are very kind.|“Grandparents” số nhiều đi với “are”; “very” tăng mức độ của “kind”.
Ông bà tôi có một khu vườn.|My grandparents have a garden.|Chủ ngữ số nhiều “grandparents” dùng “have”, không dùng “has”.
Tôi thăm ông bà vào Chủ nhật.|I visit my grandparents on Sunday.|“On” dùng trước ngày trong tuần; “visit” là đến thăm.
Ông kể chuyện cho tôi.|My grandfather tells me stories.|“Tells” đi với chủ ngữ số ít; “me” là người được nghe kể.
Bà làm bánh cho chúng tôi.|My grandmother makes cakes for us.|“Makes” đi với chủ ngữ số ít; “for us” nêu người nhận.
Tôi gọi điện cho ông bà mỗi tuần.|I call my grandparents every week.|“Every week” chỉ thói quen lặp lại; hiện tại đơn dùng “call”.
Ông bà hỏi tôi về trường học.|My grandparents ask me about school.|“Ask ... about ...” nghĩa là hỏi ai đó về một chủ đề.
Tôi yêu ông bà mình.|I love my grandparents.|“Grandparents” là tân ngữ sau động từ “love”.
Tôi muốn gặp ông bà sớm.|I want to see my grandparents soon.|“Want to + động từ nguyên mẫu” diễn tả mong muốn; “soon” là sớm.
''',
    "a1-04-08": '''
Mẹ bạn làm nghề gì?|What does your mother do?|“Your mother” là ngôi thứ ba số ít nên câu hỏi hiện tại đơn dùng “does”.
Mẹ tôi là bác sĩ.|My mother is a doctor.|Nghề nghiệp số ít “doctor” cần mạo từ “a”.
Mẹ tôi làm việc ở bệnh viện.|My mother works at a hospital.|“Works” đi với chủ ngữ số ít; “at” chỉ nơi làm việc.
Bố bạn làm nghề gì?|What does your father do?|“Does” dùng với chủ ngữ số ít “your father”; sau “does” dùng “do”.
Bố tôi là đầu bếp.|My father is a chef.|“A chef” là danh từ nghề nghiệp số ít.
Bố tôi làm việc ở nhà hàng.|My father works at a restaurant.|Chủ ngữ số ít làm “work” thêm “s”; “at” nêu nơi làm việc.
Chị bạn có đi làm không?|Does your older sister work?|Câu hỏi hiện tại đơn với “your older sister” dùng “does”.
Có, chị tôi là giáo viên.|Yes, my older sister is a teacher.|“Teacher” là nghề số ít cần “a”; “yes” trả lời khẳng định.
Chị tôi dạy ở trường tiểu học.|My older sister teaches at a primary school.|Động từ “teach” đổi thành “teaches” với chủ ngữ số ít.
Anh trai bạn làm nghề gì?|What does your older brother do?|“Does” tạo câu hỏi hiện tại đơn với chủ ngữ ngôi thứ ba số ít.
Anh tôi là kỹ sư.|My older brother is an engineer.|Dùng “an” trước âm nguyên âm đầu của “engineer”.
Anh tôi làm việc trong một văn phòng.|My older brother works in an office.|“In an office” chỉ môi trường làm việc; “an” đứng trước “office”.
Ông tôi từng là tài xế.|My grandfather was a driver.|“Was” là quá khứ của “is”, phù hợp với “từng là”.
Bà tôi là thợ may.|My grandmother is a tailor.|“A tailor” là nghề thợ may; danh từ số ít cần mạo từ “a”.
Cô tôi là y tá.|My aunt is a nurse.|“Aunt” có thể chỉ cô hoặc dì; “a nurse” là nghề số ít.
Chú tôi là nông dân.|My uncle is a farmer.|“Uncle” chỉ chú, bác hoặc cậu; “a farmer” cần mạo từ.
Em trai tôi vẫn là học sinh.|My younger brother is still a student.|“Still” diễn tả tình trạng tiếp tục; “a student” là danh từ số ít.
Tôi muốn làm nghề giống mẹ.|I want to do the same job as my mother.|“The same ... as” diễn tả giống nhau; “want to” nêu mong muốn.
Gia đình tôi làm nhiều nghề khác nhau.|My family members have different jobs.|“Family members” số nhiều nên dùng “have”; “different” đứng trước “jobs”.
Tôi tự hào về công việc của họ.|I'm proud of their work.|“Proud of” là cấu trúc diễn tả niềm tự hào; “their” chỉ người thân.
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
