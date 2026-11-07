import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-13-06": '''
Bạn thích nghề nào?|Which job do you like?|“Which job” hỏi chọn một nghề; “do you like” hỏi sở thích.
Tôi thích nghề giáo viên.|I like teaching.|“Teaching” chỉ công việc dạy học khi nói về nghề yêu thích.
Tôi muốn trở thành giáo viên.|I want to be a teacher.|“Want to be” nói nghề mong muốn; “a teacher” là tên nghề số ít.
Tôi thích giúp trẻ em học đọc.|I like helping children learn to read.|“Like helping” nêu sở thích; “learn to read” là học đọc.
Em gái tôi muốn làm bác sĩ.|My younger sister wants to be a doctor.|“Wants” đi với chủ ngữ số ít; “to be” chỉ nghề sau này.
Em ấy thích chăm sóc mọi người.|She likes taking care of people.|“Taking care of” là chăm sóc.
Bạn tôi thích nghề đầu bếp.|My friend likes cooking as a job.|“Cooking as a job” chỉ nấu ăn như một nghề.
Bạn ấy thích nấu món mới.|My friend enjoys cooking new dishes.|“Enjoys cooking” diễn tả sở thích nấu ăn.
Tôi cũng thích nghề thợ làm bánh.|I also like the job of a baker.|“Also” nghĩa là cũng; “a baker” là một thợ làm bánh.
Tôi thích mùi bánh mì mới nướng.|I like the smell of fresh bread.|“The smell of” chỉ mùi của vật; “fresh bread” là bánh mì mới.
Bạn có muốn làm lính cứu hỏa không?|Do you want to be a firefighter?|“Do you want to be” hỏi nghề muốn làm.
Có, tôi muốn giúp mọi người.|Yes, I want to help people.|“Want to help” nêu mục đích mong muốn.
Anh trai tôi thích nghề nông dân.|My older brother likes farming.|“Farming” chỉ công việc làm nông.
Anh ấy muốn trồng cây.|He wants to grow plants.|“Wants to grow” là muốn trồng; “plants” là cây.
Bạn thích làm việc trong nhà hay ngoài trời?|Do you like working indoors or outdoors?|“Indoors or outdoors” đưa ra hai kiểu nơi làm việc.
Tôi thích làm việc ngoài trời.|I like working outdoors.|“Working outdoors” nghĩa là làm việc ngoài trời.
Tôi muốn trở thành bác sĩ thú y.|I want to be a veterinarian.|“Veterinarian” là bác sĩ thú y; tên nghề số ít cần “a”.
Tôi yêu động vật.|I love animals.|“Love” chỉ mức độ yêu thích mạnh; “animals” nói chung.
Nghề nào cũng có ích theo cách riêng.|Every job is useful in its own way.|“Every job” là mỗi nghề, số ít nên dùng “is”.
Tôi muốn chọn nghề phù hợp với mình.|I want to choose a job that suits me.|“That suits me” bổ nghĩa cho nghề phù hợp với tôi.
''',
    "a1-13-07": '''
Mẹ bạn làm việc ở đâu?|Where does your mother work?|“Where” hỏi địa điểm; sau “does” dùng “work”.
Mẹ tôi làm việc ở bệnh viện.|My mother works at a hospital.|“Works at” nêu nơi làm việc; “works” đi với chủ ngữ số ít.
Mẹ bạn là bác sĩ à?|Is your mother a doctor?|Đảo “is” để hỏi nghề; “a doctor” là bác sĩ.
Không, mẹ tôi là y tá.|No, she's a nurse.|“She's” là “she is”; “a nurse” chỉ nghề y tá.
Bố bạn làm việc ở trường nào?|Which school does your father work at?|“Which school” hỏi trường cụ thể; giới từ “at” ở cuối câu tự nhiên.
Bố tôi làm việc ở trường Hoa Sen.|He works at Hoa Sen School.|“Works at” chỉ nơi làm việc; tên trường là tên riêng.
Đầu bếp làm việc ở đâu?|Where does the chef work?|“Does” đi với chủ ngữ số ít; “work” giữ nguyên dạng.
Đầu bếp làm việc trong nhà hàng.|The chef works in a restaurant.|“In a restaurant” chỉ bên trong nhà hàng.
Bạn của bạn làm việc ở tiệm bánh à?|Does your friend work at a bakery?|“Does ... work” hỏi nơi làm việc của một người.
Có, bạn ấy là thợ làm bánh.|Yes, my friend is a baker.|“A baker” nêu nghề của bạn ấy.
Cảnh sát làm việc ở đâu?|Where do police officers work?|“Police officers” số nhiều nên dùng trợ động từ “do”.
Họ làm việc ở đồn cảnh sát và ngoài đường.|They work at a police station and on the streets.|“At” chỉ đồn; “on the streets” chỉ ngoài đường.
Chú bạn làm việc trên xe buýt à?|Does your uncle work on a bus?|“On a bus” chỉ nơi làm việc của tài xế xe buýt.
Đúng, chú tôi lái xe buýt.|Yes, my uncle drives a bus.|“Drives” đi với chủ ngữ số ít; “a bus” là xe buýt.
Bà bạn làm việc ở trang trại không?|Does your grandmother work on a farm?|Tiếng Anh dùng “on a farm” khi nói làm việc ở trang trại.
Không, bà tôi đã nghỉ hưu.|No, she's retired.|“Retired” nghĩa là đã nghỉ hưu.
Bạn muốn làm việc ở đâu sau này?|Where would you like to work one day?|“Would you like” hỏi mong muốn lịch sự; “one day” chỉ tương lai.
Tôi muốn làm việc ở trường học.|I'd like to work at a school.|“I'd like to work” nói nơi muốn làm việc.
Em tôi muốn làm việc với động vật.|My younger sibling wants to work with animals.|“Work with animals” là làm việc cùng hoặc chăm sóc động vật.
Một phòng khám thú y phù hợp với em ấy.|A veterinary clinic would suit my younger sibling.|“Would suit” diễn tả nơi làm việc có thể phù hợp.
''',
    "a1-13-08": '''
Bác sĩ mặc áo choàng trắng.|The doctor wears a white coat.|“Wears” đi với chủ ngữ số ít; “white coat” là áo choàng trắng.
Áo choàng trắng giúp tôi nhận ra bác sĩ.|The white coat helps me recognize the doctor.|“Helps me recognize” là giúp tôi nhận ra.
Y tá mặc đồng phục màu xanh.|The nurse wears a blue uniform.|“A blue uniform” là một bộ đồng phục màu xanh.
Y tá cũng đeo thẻ tên.|The nurse also wears a name badge.|“Also” bổ sung chi tiết; “name badge” là thẻ tên.
Lính cứu hỏa mặc đồ bảo hộ.|Firefighters wear protective clothing.|“Protective clothing” là quần áo bảo hộ; “firefighters” số nhiều.
Mũ của lính cứu hỏa bảo vệ đầu.|The firefighter's helmet protects the head.|“Firefighter's” chỉ sở hữu; “protects” đi với “helmet” số ít.
Cảnh sát mặc đồng phục màu xanh đậm.|The police officer wears a dark blue uniform.|“Dark blue” là xanh đậm; màu đứng trước danh từ.
Tôi nhìn thấy huy hiệu trên áo cảnh sát.|I see a badge on the officer's shirt.|“On” chỉ huy hiệu gắn trên áo; “officer's” là sở hữu.
Đầu bếp mặc áo trắng.|The chef wears a white jacket.|“Chef's jacket” thường là áo bếp; “wears” nói trang phục đi làm.
Đầu bếp đội mũ cao.|The chef wears a tall hat.|Tiếng Anh dùng “wear a hat” để diễn tả đội mũ.
Thợ làm bánh đeo tạp dề.|The baker wears an apron.|“An” đứng trước “apron”; “wears” là đeo hoặc mặc.
Chiếc tạp dề giữ quần áo sạch.|The apron keeps the clothes clean.|“Keep ... clean” nghĩa là giữ cho sạch.
Nông dân đi ủng khi làm việc.|The farmer wears boots at work.|“Boots” là ủng, thường số nhiều; “at work” là khi làm việc.
Nông dân đội mũ khi trời nắng.|The farmer wears a hat when it's sunny.|“When” chỉ lúc trời nắng; “wears a hat” là đội mũ.
Giáo viên đeo thẻ tên ở trường.|The teacher wears a name badge at school.|“At school” chỉ nơi; “name badge” là thẻ tên.
Tài xế xe buýt mặc áo đồng phục.|The bus driver wears a uniform shirt.|“Uniform shirt” là áo thuộc bộ đồng phục.
Hãy nhìn đồng phục trong hình.|Look at the uniform in the picture.|“Look at” là nhìn; “in the picture” chỉ trong hình.
Người mặc đồ bảo hộ là lính cứu hỏa.|The person in protective clothing is a firefighter.|“In protective clothing” mô tả người đang mặc đồ bảo hộ.
Người đeo tạp dề là thợ làm bánh.|The person wearing an apron is a baker.|“Wearing an apron” bổ nghĩa cho người được nói đến.
Đồng phục giúp nhận biết một số nghề.|Uniforms help us recognize some jobs.|“Help us recognize” là giúp nhận ra; “uniforms” số nhiều.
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
