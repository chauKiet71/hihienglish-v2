import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-13-12": '''
Hãy đọc tấm thẻ của Lan.|Read Lan's card.|“Lan's” chỉ tấm thẻ của Lan; “read” là đọc.
Thẻ ghi: “Mẹ tôi là bác sĩ.”|The card says, “My mother is a doctor.”|“Says” giới thiệu nội dung trên thẻ; tên nghề cần “a”.
Mẹ Lan làm nghề gì?|What does Lan's mother do?|“What does ... do?” hỏi nghề nghiệp của một người.
Mẹ Lan là bác sĩ.|Lan's mother is a doctor.|“Lan's” chỉ sở hữu; “a doctor” nêu nghề.
Hãy đọc dòng tiếp theo.|Read the next line.|“Next line” là dòng tiếp theo trong văn bản.
Dòng đó ghi: “Bố tôi là giáo viên.”|It says, “My father is a teacher.”|“It says” dẫn nội dung dòng chữ; “a teacher” là giáo viên.
Bố Lan làm việc ở đâu?|Where does Lan's father work?|“Where” hỏi nơi làm việc; sau “does” dùng “work”.
Giáo viên thường làm việc ở trường.|Teachers usually work at schools.|“Usually” nói điều thường gặp; “teachers” số nhiều đi với “work”.
Hãy nối bố Lan với trường học.|Match Lan's father with the school.|“Match ... with” là ghép hai mục liên quan.
Hãy nối mẹ Lan với bệnh viện.|Match Lan's mother with the hospital.|“With” nối người với nơi làm việc phù hợp.
Đọc tấm thẻ thứ hai.|Read the second card.|“Second” là thứ hai; đứng trước danh từ “card”.
Thẻ này nói về gia đình Bình.|This card is about Binh's family.|“Is about” nêu chủ đề của thẻ; “Binh's” là sở hữu.
Bố Bình là đầu bếp.|Binh's father is a chef.|“A chef” là đầu bếp chuyên nghiệp.
Đầu bếp làm việc ở đâu?|Where does a chef work?|Sau “does” dùng động từ nguyên mẫu “work”.
Đầu bếp làm việc trong nhà hàng.|A chef works in a restaurant.|“Works” đi với chủ ngữ số ít; “in” chỉ trong nhà hàng.
Mẹ Bình là thợ làm bánh.|Binh's mother is a baker.|“A baker” là thợ làm bánh.
Thợ làm bánh làm việc ở tiệm bánh.|A baker works at a bakery.|“At a bakery” chỉ nơi làm việc.
Hãy chọn nơi làm việc của mẹ Bình.|Choose Binh's mother's workplace.|“Workplace” là nơi làm việc; hai dấu sở hữu xác định mẹ của Bình.
Đáp án đúng là tiệm bánh.|The correct answer is the bakery.|“Correct answer” là đáp án đúng; “the bakery” là nơi đã nhắc.
Bố mẹ Bình có cùng nơi làm việc không?|Do Binh's parents work at the same place?|“The same place” nghĩa là cùng một nơi; “parents” số nhiều đi với “do”.
''',
    "a1-13-13": '''
Nghề nào giúp người bệnh?|Which job helps sick people?|“Which job” hỏi một nghề; “helps” đi với “job” số ít.
Bác sĩ giúp người bệnh.|A doctor helps sick people.|“A doctor” nêu một nghề; “helps” là giúp.
Bác sĩ làm gì mỗi ngày?|What does a doctor do every day?|“What does ... do” hỏi công việc thường làm.
Bác sĩ khám bệnh cho bệnh nhân.|A doctor examines patients.|“Examines” nghĩa là khám bệnh cho ai.
Bạn có thích nghề bác sĩ không?|Do you like the job of a doctor?|“Do you like” hỏi sở thích; “the job of” chỉ nghề.
Có, tôi thích giúp mọi người.|Yes, I like helping people.|“Like helping” diễn tả sở thích làm việc gì.
Ai làm bánh mì?|Who makes bread?|“Who” hỏi người; “bread” không đếm được.
Thợ làm bánh làm bánh mì.|A baker makes bread.|“Makes” đi với chủ ngữ số ít “a baker”.
Bạn có thích làm bánh không?|Do you like baking?|“Like baking” là thích làm bánh.
Có, tôi muốn làm thợ làm bánh.|Yes, I want to be a baker.|“Want to be” chỉ nghề muốn làm.
Nông dân làm gì trên trang trại?|What does a farmer do on a farm?|“On a farm” là ở trang trại; “does” tạo câu hỏi.
Nông dân trồng cây và nuôi động vật.|A farmer grows plants and raises animals.|“Grows” là trồng; “raises” là nuôi.
Bạn có muốn làm việc ngoài trời không?|Do you want to work outdoors?|“Outdoors” là ngoài trời; “want to work” chỉ mong muốn.
Có, tôi thích làm việc ở trang trại.|Yes, I like working on a farm.|“Like working” diễn tả sở thích; “on a farm” chỉ nơi.
Lính cứu hỏa làm gì khi có cháy?|What does a firefighter do when there's a fire?|“When” chỉ tình huống; “there's a fire” là có cháy.
Lính cứu hỏa dập lửa và giúp mọi người.|A firefighter puts out the fire and helps people.|“Puts out” là dập; “and” nối hai hành động.
Bạn muốn làm lính cứu hỏa à?|Do you want to be a firefighter?|“Want to be” hỏi nghề muốn làm.
Tôi thích nghề đó, nhưng tôi muốn làm giáo viên.|I like that job, but I want to be a teacher.|“But” nối hai ý khác nhau về sở thích và lựa chọn.
Vì sao bạn thích nghề giáo viên?|Why do you like teaching?|“Why” hỏi lý do; “teaching” chỉ nghề dạy học.
Vì tôi thích giúp trẻ em học.|Because I like helping children learn.|“Because” nêu lý do; “helping ... learn” là giúp ai học.
''',
    "a1-13-14": '''
Hãy viết câu hỏi về nơi làm việc của bác sĩ.|Write a question about where a doctor works.|“Where a doctor works” là mệnh đề chỉ nơi làm việc.
Bác sĩ làm việc ở đâu?|Where does a doctor work?|Sau “does” dùng động từ nguyên mẫu “work”.
Bác sĩ làm việc ở bệnh viện.|A doctor works at a hospital.|“Works at” chỉ nơi làm việc; “a hospital” là một bệnh viện.
Hãy viết câu hỏi về nơi làm việc của đầu bếp.|Write a question about where a chef works.|“A chef” là một đầu bếp; “where” hỏi địa điểm.
Đầu bếp làm việc ở đâu?|Where does a chef work?|“Does” đi với “a chef” số ít; “work” không thêm “s”.
Đầu bếp làm việc trong nhà hàng.|A chef works in a restaurant.|“In a restaurant” chỉ bên trong nhà hàng.
Hãy mô tả đồng phục của bác sĩ.|Describe a doctor's uniform.|“Doctor's” chỉ sở hữu; “describe” là mô tả.
Bác sĩ mặc áo choàng trắng.|The doctor wears a white coat.|“Wears” đi với chủ ngữ số ít; màu đứng trước “coat”.
Y tá thường đeo thẻ tên.|A nurse often wears a name badge.|“Often” chỉ tần suất; “name badge” là thẻ tên.
Lính cứu hỏa mặc đồ bảo hộ.|A firefighter wears protective clothing.|“Protective clothing” là quần áo bảo hộ.
Mũ của lính cứu hỏa có màu vàng.|The firefighter's helmet is yellow.|“Firefighter's” là sở hữu; “is yellow” chỉ màu mũ.
Cảnh sát mặc đồng phục màu xanh đậm.|A police officer wears a dark blue uniform.|“Dark blue” là xanh đậm, đứng trước danh từ.
Thợ làm bánh đeo tạp dề.|A baker wears an apron.|“An apron” là một chiếc tạp dề; “an” đứng trước nguyên âm.
Đầu bếp đội mũ trắng.|The chef wears a white hat.|Tiếng Anh dùng “wear a hat” để nói đội mũ.
Hãy viết nơi làm việc của lính cứu hỏa.|Write the firefighter's workplace.|“Workplace” là nơi làm việc; “firefighter's” chỉ của lính cứu hỏa.
Lính cứu hỏa làm việc ở trạm cứu hỏa.|A firefighter works at a fire station.|“At a fire station” chỉ nơi làm việc.
Nông dân đi ủng trên trang trại.|The farmer wears boots on the farm.|“Boots” là ủng, số nhiều; “on the farm” chỉ nơi.
Tài xế xe buýt có thể mặc áo đồng phục.|A bus driver may wear a uniform shirt.|“May” chỉ khả năng; sau “may” dùng “wear” nguyên mẫu.
Hãy chọn người mặc tạp dề trong hình.|Choose the person wearing an apron in the picture.|“Wearing an apron” bổ nghĩa cho người cần chọn.
Người đó là thợ làm bánh.|That person is a baker.|“That person” chỉ người trong hình; “a baker” nêu nghề.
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
