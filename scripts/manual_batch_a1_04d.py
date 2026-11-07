import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-04-09": '''
Đây là sơ đồ gia đình của tôi.|This is my family tree.|“Family tree” là sơ đồ quan hệ gia đình; “this is” giới thiệu hình đang xem.
An ở giữa sơ đồ.|An is in the middle of the tree.|“In the middle of” chỉ vị trí giữa; tên riêng “An” đi với “is”.
Mai là mẹ của An.|Mai is An's mother.|Dấu sở hữu “'s” sau “An” diễn tả mẹ của An.
Nam là bố của An.|Nam is An's father.|“An's father” là cụm sở hữu; “father” nghĩa là bố.
Mai và Nam là bố mẹ của An.|Mai and Nam are An's parents.|Hai tên nối bằng “and” tạo chủ ngữ số nhiều nên dùng “are”.
Lan là chị gái của An.|Lan is An's older sister.|“Older sister” là chị gái; “An's” cho biết quan hệ với An.
Huy là em trai của An.|Huy is An's younger brother.|“Younger brother” là em trai; “is” đi với tên riêng số ít.
Lan và Huy là anh chị em của An.|Lan and Huy are An's siblings.|“Siblings” là anh chị em; hai người nối bằng “and” đi với “are”.
Bình là ông của An.|Binh is An's grandfather.|“Grandfather” là ông; “An's” là sở hữu cách.
Hoa là bà của An.|Hoa is An's grandmother.|“Grandmother” là bà; câu dùng “is” với tên riêng số ít.
Bình và Hoa là ông bà của An.|Binh and Hoa are An's grandparents.|“Grandparents” là số nhiều; chủ ngữ gồm hai người dùng “are”.
Mai là con gái của Bình.|Mai is Binh's daughter.|“Daughter” là con gái; “Binh's” xác định người bố.
Nam là con trai của Minh.|Nam is Minh's son.|“Son” là con trai; dấu “'s” chỉ quan hệ gia đình.
Minh là ông của An.|Minh is An's grandfather.|“An's grandfather” diễn tả ông của An; “is” đi với “Minh”.
Hai người ở trên cùng là ông bà.|The two people at the top are the grandparents.|“The two people” là số nhiều nên đi với “are”; “at the top” chỉ vị trí trên cùng.
Người ở dưới Mai là An.|The person below Mai is An.|“Below” chỉ vị trí thấp hơn trên sơ đồ; “the person” số ít dùng “is”.
Ai là chị gái của An?|Who is An's older sister?|“Who” hỏi người; “older sister” nêu quan hệ cần tìm.
Lan đứng bên trái An trên sơ đồ.|Lan is to the left of An on the tree.|“To the left of” chỉ vị trí bên trái; “on the tree” nói vị trí trên sơ đồ.
An có bao nhiêu anh chị em?|How many siblings does An have?|“An” số ít nên câu hỏi hiện tại đơn dùng “does”; sau “does” dùng “have”.
An có hai anh chị em.|An has two siblings.|“An” số ít nên “have” đổi thành “has”; “siblings” số nhiều sau “two”.
''',
    "a1-04-10": '''
Tôi sống cùng gia đình mình.|I live with my family.|“Live with” nghĩa là sống cùng; hiện tại đơn nói tình trạng hiện nay.
Gia đình tôi có năm người.|There are five people in my family.|“There are” dùng để giới thiệu số lượng nhiều hơn một.
Gia đình tôi gồm bố mẹ và hai anh chị em.|My family includes my parents and two siblings.|“My family” số ít nên “include” thêm “s”; “siblings” là anh chị em.
Mẹ tôi tên là Hà.|My mother's name is Ha.|Dấu sở hữu “'s” chỉ tên của mẹ; “name” số ít đi với “is”.
Bố tôi tên là Long.|My father's name is Long.|“Father's name” là cụm sở hữu; tên riêng “Long” viết hoa.
Mẹ tôi là giáo viên.|My mother is a teacher.|Nghề nghiệp số ít “teacher” cần mạo từ “a”.
Bố tôi là tài xế.|My father is a driver.|“A driver” là một tài xế; chủ ngữ số ít dùng “is”.
Chị gái tôi tên là Linh.|My older sister's name is Linh.|“Older sister” là chị gái; dấu sở hữu “'s” nêu tên của chị.
Chị ấy học đại học.|She is at university.|“At university” nói người đang học đại học trong cách dùng Anh-Anh.
Em trai tôi tên là Sơn.|My younger brother's name is Son.|“Younger brother” là em trai; “name” số ít dùng “is”.
Em ấy vẫn học tiểu học.|He is still in primary school.|“Still” diễn tả tình trạng tiếp tục; “in primary school” là học tiểu học.
Tôi là con thứ hai.|I am the second child.|“Second” là số thứ tự; “the” dùng trước vị trí xác định trong gia đình.
Chúng tôi sống ở Đà Lạt.|We live in Da Lat.|“In” dùng trước tên thành phố; “we” là cả gia đình.
Nhà chúng tôi có một khu vườn.|Our house has a garden.|“Our house” là chủ ngữ số ít nên dùng “has”.
Chúng tôi ăn sáng cùng nhau.|We have breakfast together.|“Have breakfast” là cách nói tự nhiên cho việc ăn sáng; “together” là cùng nhau.
Mẹ tôi thường nấu bữa tối.|My mother often cooks dinner.|“Often” chỉ tần suất; chủ ngữ số ít làm “cook” thêm “s”.
Bố tôi kể chuyện vào buổi tối.|My father tells stories in the evening.|“Tells” đi với “my father”; “in the evening” chỉ buổi tối.
Tôi chơi cùng em trai sau giờ học.|I play with my younger brother after school.|“Play with” nghĩa là chơi cùng; “after school” là sau giờ học.
Chúng tôi thăm ông bà vào Chủ nhật.|We visit our grandparents on Sunday.|“On” đứng trước ngày trong tuần; “our” chỉ ông bà của cả gia đình.
Tôi rất yêu gia đình mình.|I love my family very much.|“Very much” đặt cuối câu để nhấn mạnh tình cảm.
''',
    "a1-04-11": '''
Tôi nghe thấy từ “mother”.|I hear the word “mother”.|“Hear” dùng với điều nghe được; “mother” nghĩa là mẹ.
Từ “mother” chỉ người mẹ.|The word “mother” means a female parent.|“Means” đi với chủ ngữ số ít “the word”; “a female parent” giải thích nghĩa của “mother”.
Tôi nghe thấy từ “father”.|I hear the word “father”.|“The word father” xác định từ vừa được nghe.
Từ “father” chỉ người bố.|The word “father” means a male parent.|“Means” là động từ ngôi thứ ba số ít; “a male parent” giải thích nghĩa của “father”.
Người nói vừa nhắc đến bố mẹ.|The speaker mentioned the parents.|“Mentioned” là quá khứ của “mention”, nói điều người nói vừa nhắc.
Tôi nghe thấy từ “brother”.|I hear the word “brother”.|“Brother” nghĩa là anh hoặc em trai; “hear” nhấn mạnh âm thanh.
Tôi nghe thấy từ “sister”.|I hear the word “sister”.|“Sister” nghĩa là chị hoặc em gái; tên từ được đặt trong dấu ngoặc kép.
Họ có một con trai và một con gái.|They have a son and a daughter.|“A son” là một con trai, “a daughter” là một con gái; “they” dùng “have”.
Người phụ nữ này là bà.|This woman is the grandmother.|“This woman” số ít đi với “is”; “the grandmother” chỉ bà trong ngữ cảnh đang nói.
Người đàn ông này là ông.|This man is the grandfather.|“This man” số ít đi với “is”; “grandfather” là ông.
Tôi nghe thấy hai cái tên.|I hear two names.|“Names” là số nhiều sau “two”; “hear” nói điều được nghe.
Tên thứ nhất là Mai.|The first name is Mai.|“First” là số thứ tự; “the first name” số ít dùng “is”.
Tên thứ hai là Nam.|The second name is Nam.|“Second” nêu vị trí thứ hai; “name” số ít dùng “is”.
Mai có phải là mẹ không?|Is Mai the mother?|Câu hỏi với “be” đảo “is” lên trước chủ ngữ “Mai”.
Vâng, Mai là mẹ.|Yes, Mai is the mother.|“Yes” xác nhận; “the mother” chỉ vai trò đã được hỏi.
Nam có phải là bố không?|Is Nam the father?|“Is” đứng đầu câu hỏi với chủ ngữ số ít “Nam”.
Vâng, Nam là bố.|Yes, Nam is the father.|“The father” chỉ người bố trong câu chuyện đang nghe.
Gia đình này có bao nhiêu người?|How many people are in this family?|“How many” hỏi số lượng; “people” số nhiều đi với “are”.
Gia đình này có bốn người.|There are four people in this family.|“There are” dùng với số lượng “four people”.
Hãy chọn bức ảnh đúng.|Choose the correct picture.|Câu mệnh lệnh bắt đầu bằng “Choose”; “correct” đứng trước danh từ “picture”.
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
