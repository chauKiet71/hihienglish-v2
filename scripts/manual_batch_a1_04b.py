import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-04-03": '''
Tôi có một anh trai.|I have an older brother.|“Older brother” là anh trai; “an” đứng trước âm nguyên âm đầu của “older”.
Tôi có một em trai.|I have a younger brother.|“Younger brother” là em trai; danh từ số ít cần mạo từ “a”.
Tôi có một chị gái.|I have an older sister.|“Older sister” là chị gái; “an” dùng trước “older”.
Tôi có một em gái.|I have a younger sister.|“Younger sister” là em gái; “a” dùng với một người.
Tôi có hai anh trai.|I have two older brothers.|Sau số “two”, danh từ “brother” dùng số nhiều “brothers”.
Tôi có ba chị em gái.|I have three sisters.|“Sisters” là dạng số nhiều sau số “three”; tiếng Anh không nêu rõ chị hay em trong câu này.
Tôi là con một.|I'm an only child.|“An only child” là cụm cố định nghĩa là con một; “an” đứng trước âm nguyên âm của “only”.
Bạn có anh chị em không?|Do you have any brothers or sisters?|Câu hỏi hiện tại đơn với “you” dùng “do”; “any” thường dùng trong câu hỏi.
Có, tôi có một em gái.|Yes, I have a younger sister.|“Yes” xác nhận; “a younger sister” chỉ một em gái.
Không, tôi không có anh chị em.|No, I don't have any brothers or sisters.|“Don't have any” diễn tả không có người nào trong nhóm được hỏi.
Anh trai tôi tên là Huy.|My older brother's name is Huy.|Dấu sở hữu “'s” sau “brother” diễn tả tên của anh trai.
Em gái tôi tên là Mi.|My younger sister's name is Mi.|“Younger sister's name” là cụm sở hữu, chủ ngữ số ít đi với “is”.
Anh trai tôi thích bóng đá.|My older brother likes football.|Chủ ngữ số ít làm động từ “like” thêm “s”.
Em trai tôi thích vẽ.|My younger brother likes drawing.|Sau “likes” có thể dùng dạng “-ing” để nói sở thích.
Chị gái tôi học cùng trường với tôi.|My older sister goes to the same school as me.|“The same ... as” diễn tả cùng một trường; “goes” đi với chủ ngữ số ít.
Em gái tôi vẫn học tiểu học.|My younger sister is still in primary school.|“Still” diễn tả tình trạng tiếp tục; “in primary school” là học tiểu học.
Chúng tôi chơi cùng nhau mỗi tối.|We play together every evening.|“Together” nghĩa là cùng nhau; “every evening” chỉ thói quen.
Anh trai tôi giúp tôi học bài.|My older brother helps me study.|“Helps” đi với chủ ngữ số ít; sau “help me” có thể dùng động từ nguyên mẫu “study”.
Tôi và em trai rất thân nhau.|My younger brother and I are close.|Hai người nối bằng “and” là chủ ngữ số nhiều nên dùng “are”.
Tôi yêu các anh chị em của mình.|I love my brothers and sisters.|“Brothers and sisters” là cách nói chung về anh chị em trong gia đình.
''',
    "a1-04-04": '''
Gia đình bạn có bao nhiêu người?|How many people are in your family?|“How many” hỏi số lượng; “people” là danh từ số nhiều nên dùng “are”.
Gia đình tôi có bốn người.|There are four people in my family.|“There are” giới thiệu số lượng người; “people” là số nhiều.
Bạn sống cùng mấy người?|How many people do you live with?|“How many people” hỏi số người; câu hỏi với “you” dùng trợ động từ “do”.
Tôi sống cùng ba người.|I live with three people.|“Live with” nghĩa là sống cùng; “people” dùng sau số lớn hơn một.
Bạn có mấy anh chị em?|How many brothers and sisters do you have?|“How many” đứng trước danh từ số nhiều; “do” tạo câu hỏi.
Tôi có hai anh chị em.|I have two siblings.|“Siblings” là từ chung cho anh chị em; sau “two” dùng số nhiều.
Nhà bạn có bao nhiêu trẻ em?|How many children are in your family?|“Children” là dạng số nhiều bất quy tắc của “child”.
Gia đình tôi có hai trẻ em.|There are two children in my family.|“There are” đi với “two children” số nhiều.
Bạn có bao nhiêu anh trai?|How many older brothers do you have?|“Older brothers” là anh trai ở dạng số nhiều trong câu hỏi số lượng.
Tôi có một anh trai.|I have one older brother.|Sau “one”, danh từ “brother” dùng số ít.
Bạn có bao nhiêu em gái?|How many younger sisters do you have?|“How many” hỏi số lượng em gái; “sisters” dùng số nhiều trong câu hỏi.
Tôi không có em gái nào.|I don't have any younger sisters.|“Don't have any” diễn tả không có; “sisters” dùng số nhiều.
Gia đình bạn có đông không?|Is your family big?|“Your family” được xem là một nhóm nên câu hỏi với “be” dùng “is”.
Gia đình tôi khá đông.|My family is quite big.|“Quite” đứng trước tính từ “big” để chỉ mức độ khá.
Gia đình tôi nhỏ thôi.|My family is small.|“My family” là chủ ngữ số ít đi với “is”.
Trong ảnh có bao nhiêu người?|How many people are in the photo?|“In the photo” chỉ người xuất hiện trong ảnh; “people” số nhiều dùng “are”.
Trong ảnh có năm người.|There are five people in the photo.|“There are” đi với số lượng nhiều hơn một.
Có ba người lớn và hai trẻ em.|There are three adults and two children.|“Adults” và “children” đều là danh từ số nhiều.
Bạn đã đếm cả ông bà chưa?|Did you count your grandparents too?|“Did” tạo câu hỏi về việc vừa đếm; sau “did” dùng “count”.
Có, tôi đã đếm tất cả mọi người.|Yes, I counted everyone.|“Counted” là quá khứ của “count”; “everyone” nghĩa là tất cả mọi người.
''',
    "a1-04-05": '''
Mẹ bạn bao nhiêu tuổi?|How old is your mother?|“How old” hỏi tuổi; “your mother” số ít nên dùng “is”.
Mẹ tôi bốn mươi tuổi.|My mother is forty years old.|Mẫu “be + số tuổi + years old” dùng để nói tuổi.
Bố bạn bao nhiêu tuổi?|How old is your father?|Trong câu hỏi với “be”, “is” đứng trước chủ ngữ “your father”.
Bố tôi bốn mươi ba tuổi.|My father is forty-three years old.|Số ghép “forty-three” dùng dấu gạch nối; “years” số nhiều.
Anh trai bạn bao nhiêu tuổi?|How old is your older brother?|“Older brother” là anh trai; chủ ngữ số ít dùng “is”.
Anh trai tôi mười tám tuổi.|My older brother is eighteen years old.|“Eighteen” là mười tám; “brother” đi với “is”.
Em gái bạn bao nhiêu tuổi?|How old is your younger sister?|“Younger sister” là em gái; câu hỏi dùng “is”.
Em gái tôi chín tuổi.|My younger sister is nine years old.|Danh từ số ít “sister” đi với “is”; số tuổi đi với “years old”.
Ông bạn bao nhiêu tuổi?|How old is your grandfather?|“Grandfather” là ông; “how old” hỏi tuổi.
Ông tôi bảy mươi lăm tuổi.|My grandfather is seventy-five years old.|“Seventy-five” là số ghép dùng dấu gạch nối.
Bà bạn bao nhiêu tuổi?|How old is your grandmother?|“Your grandmother” là chủ ngữ số ít nên câu hỏi dùng “is”.
Bà tôi bảy mươi hai tuổi.|My grandmother is seventy-two years old.|“Seventy-two” dùng dấu gạch nối; “years” số nhiều.
Em bé này bao nhiêu tuổi?|How old is this baby?|“This baby” số ít nên dùng “is” trong câu hỏi.
Em bé này một tuổi.|This baby is one year old.|Sau số “one”, danh từ “year” dùng số ít.
Hai anh em tôi bằng tuổi nhau.|My brother and I are the same age.|Hai người tạo chủ ngữ số nhiều nên dùng “are”; “the same age” là bằng tuổi.
Chị tôi lớn hơn tôi ba tuổi.|My older sister is three years older than me.|“Older than” là so sánh hơn; “three years” chỉ chênh lệch tuổi.
Em trai tôi nhỏ hơn tôi hai tuổi.|My younger brother is two years younger than me.|“Younger than” diễn tả ít tuổi hơn; “two years” số nhiều.
Năm nay mẹ tôi tròn bốn mươi mốt tuổi.|My mother turns forty-one this year.|Chủ ngữ số ít làm “turn” thêm “s”; “forty-one” là số ghép.
Năm tới bố tôi tròn năm mươi tuổi.|My father turns fifty next year.|Hiện tại đơn có thể dùng với sự kiện dự kiến; “next year” chỉ năm tới.
Tôi muốn nhớ tuổi của mọi người trong nhà.|I want to remember everyone's age.|“Want to + động từ nguyên mẫu” diễn tả mong muốn; “everyone's age” là sở hữu cách.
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
