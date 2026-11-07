import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-04-12": '''
Đây là gia đình của Mai.|This is Mai's family.|“Mai's” là sở hữu cách, nghĩa là gia đình của Mai.
Gia đình Mai có bốn người.|There are four people in Mai's family.|“There are” giới thiệu số lượng; “people” là số nhiều.
Mai có một anh trai.|Mai has an older brother.|“Mai” số ít nên dùng “has”; “an” đứng trước “older”.
Anh trai Mai tên là Huy.|Mai's older brother is called Huy.|“Is called” giới thiệu tên của một người; “Mai's” chỉ quan hệ.
Huy mười sáu tuổi.|Huy is sixteen years old.|Tuổi dùng mẫu “be + số tuổi + years old”.
Mai mười hai tuổi.|Mai is twelve years old.|Tên riêng “Mai” số ít nên dùng “is”.
Ai lớn tuổi hơn?|Who is older?|“Who” hỏi người; “older” là dạng so sánh hơn của “old”.
Huy lớn tuổi hơn Mai.|Huy is older than Mai.|“Older than” diễn tả lớn tuổi hơn người khác.
Mai có em gái không?|Does Mai have a younger sister?|“Mai” là chủ ngữ số ít nên câu hỏi hiện tại đơn dùng “does”.
Không, Mai không có em gái.|No, Mai doesn't have a younger sister.|“Doesn't have” phủ định hiện tại đơn với chủ ngữ số ít.
Bố Mai là bác sĩ.|Mai's father is a doctor.|Nghề nghiệp số ít “doctor” cần mạo từ “a”.
Mẹ Mai là giáo viên.|Mai's mother is a teacher.|“Mai's mother” số ít đi với “is”; “teacher” cần “a”.
Huy là anh trai của ai?|Whose older brother is Huy?|“Whose” hỏi quan hệ sở hữu; “older brother” là anh trai.
Huy là anh trai của Mai.|Huy is Mai's older brother.|Dấu “'s” sau “Mai” diễn tả quan hệ gia đình.
Gia đình của An có ba người.|There are three people in An's family.|“There are” đi với “three people” số nhiều.
An là con một.|An is an only child.|“An only child” là cụm chỉ người không có anh chị em.
An có anh chị em không?|Does An have any siblings?|“Any” thường dùng trong câu hỏi; “siblings” chỉ anh chị em.
Không, An không có anh chị em.|No, An doesn't have any siblings.|“Doesn't have any” diễn tả không có người nào trong nhóm đó.
Gia đình nào đông người hơn?|Which family is bigger?|“Which” hỏi lựa chọn giữa các gia đình; “bigger” là so sánh hơn.
Gia đình Mai đông người hơn.|Mai's family is bigger.|“Mai's family” số ít dùng “is”; “bigger” chỉ quy mô lớn hơn.
''',
    "a1-04-13": '''
Đây là ông của tôi.|This is my grandfather.|“This is” giới thiệu người ở gần; “grandfather” là ông.
Ông bạn tên là gì?|What is your grandfather's name?|Dấu sở hữu “'s” chỉ tên của ông; “name” số ít dùng “is”.
Ông tôi tên là Hải.|My grandfather's name is Hai.|“Grandfather's name” là cụm sở hữu; tên riêng viết hoa.
Ông bạn bao nhiêu tuổi?|How old is your grandfather?|“How old” hỏi tuổi; “your grandfather” số ít dùng “is”.
Ông tôi bảy mươi bốn tuổi.|My grandfather is seventy-four years old.|“Seventy-four” là số ghép dùng dấu gạch nối.
Ông bạn sống ở đâu?|Where does your grandfather live?|Câu hỏi hiện tại đơn với chủ ngữ số ít dùng “does”; sau đó là “live”.
Ông tôi sống ở Huế.|My grandfather lives in Hue.|“Lives” đi với chủ ngữ số ít; “in” dùng trước thành phố.
Đây là bà của tôi.|This is my grandmother.|“Grandmother” nghĩa là bà; “this is” dùng để giới thiệu.
Bà bạn tên là gì?|What is your grandmother's name?|“Grandmother's” là sở hữu cách; “name” số ít dùng “is”.
Bà tôi tên là Lan.|My grandmother's name is Lan.|“My grandmother's name” là chủ ngữ số ít nên dùng “is”.
Bà bạn bao nhiêu tuổi?|How old is your grandmother?|“How old” hỏi tuổi; chủ ngữ số ít đi với “is”.
Bà tôi bảy mươi tuổi.|My grandmother is seventy years old.|Tuổi dùng động từ “be”; “seventy” là bảy mươi.
Bà tôi trẻ hơn ông bốn tuổi.|My grandmother is four years younger than my grandfather.|“Younger than” là so sánh hơn; “four years” chỉ chênh lệch.
Ông bà bạn có sống cùng nhau không?|Do your grandparents live together?|“Grandparents” là số nhiều nên câu hỏi hiện tại đơn dùng “do”.
Có, họ sống cùng nhau.|Yes, they live together.|“They” số nhiều dùng “live”; “together” là cùng nhau.
Bạn có thường thăm ông bà không?|Do you often visit your grandparents?|“Often” là trạng từ tần suất, đứng trước động từ “visit”.
Tôi thăm ông bà mỗi Chủ nhật.|I visit my grandparents every Sunday.|“Every Sunday” nói thói quen hằng tuần, không cần “on”.
Ông bà bạn thích làm gì?|What do your grandparents like doing?|“Grandparents” số nhiều nên dùng “do”; sau “like” có thể dùng “doing”.
Ông tôi thích đọc sách.|My grandfather likes reading books.|“Likes” đi với chủ ngữ số ít; “reading” chỉ sở thích.
Bà tôi thích chăm sóc cây.|My grandmother likes taking care of plants.|“Take care of” nghĩa là chăm sóc; sau “likes” dùng dạng “-ing”.
''',
    "a1-04-14": '''
Gia đình tôi có bốn người.|There are four people in my family.|“There are” giới thiệu số lượng nhiều hơn một; “people” là số nhiều.
Đây là bố tôi.|This is my father.|“This is” dùng để giới thiệu người; “my” chỉ quan hệ.
Bố tôi là giáo viên.|My father is a teacher.|Nghề nghiệp số ít “teacher” cần mạo từ “a”.
Bố tôi làm việc ở trường.|My father works at a school.|Chủ ngữ số ít làm “work” thêm “s”; “at” nêu nơi làm việc.
Đây là mẹ tôi.|This is my mother.|“Mother” là mẹ; “this is” giới thiệu người ở gần.
Mẹ tôi là y tá.|My mother is a nurse.|“A nurse” là danh từ nghề nghiệp số ít.
Mẹ tôi làm việc ở bệnh viện.|My mother works at a hospital.|“Works” đi với chủ ngữ số ít “my mother”.
Tôi có một chị gái.|I have an older sister.|“Older sister” là chị gái; “an” đứng trước âm nguyên âm của “older”.
Chị tôi là sinh viên.|My older sister is a university student.|“A” dùng trước âm /j/ của “university”; “student” là vai trò số ít.
Chị tôi học ở Hà Nội.|My older sister studies in Hanoi.|Động từ “study” đổi thành “studies” với chủ ngữ số ít.
Tôi là học sinh.|I'm a student.|“I'm” là “I am”; “student” số ít cần mạo từ “a”.
Ông tôi là nông dân.|My grandfather is a farmer.|“A farmer” là nghề số ít; “my grandfather” đi với “is”.
Bà tôi từng là thợ may.|My grandmother was a tailor.|“Was” là quá khứ của “is”, phù hợp với “từng là”.
Cô tôi là bác sĩ.|My aunt is a doctor.|“Aunt” có thể chỉ cô hoặc dì; “doctor” số ít cần “a”.
Chú tôi là tài xế.|My uncle is a driver.|“Uncle” là chú, bác hoặc cậu; nghề số ít cần “a”.
Em trai tôi vẫn đi học.|My younger brother is still at school.|“Still” diễn tả tình trạng tiếp tục; “at school” là đang đi học.
Mẹ tôi thích công việc của mình.|My mother likes her job.|Chủ ngữ số ít làm “like” thêm “s”; “her” chỉ công việc của mẹ.
Bố tôi rất bận vào thứ Hai.|My father is very busy on Monday.|“Very” đứng trước tính từ “busy”; “on” dùng với thứ.
Gia đình tôi làm nhiều công việc khác nhau.|My family members do different jobs.|“Family members” số nhiều nên dùng “do”; “different” bổ nghĩa cho “jobs”.
Tôi tự hào về gia đình mình.|I'm proud of my family.|“Proud of” là cấu trúc diễn tả niềm tự hào về ai hoặc điều gì.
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
