import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-12-15": '''
Hôm nay bạn đến trường lúc mấy giờ?|What time did you get to school today?|“Did” hỏi thời điểm trong quá khứ; sau “did” dùng “get”.
Tôi đến lúc bảy giờ.|I got there at seven.|“Got” là quá khứ của “get”; “there” thay cho trường.
Tiết đầu tiên của bạn là môn gì?|What was your first class?|“Was” dùng để hỏi về tiết học đã diễn ra.
Tiết đầu là môn tiếng Anh.|My first class was English.|“Was” nối tiết đầu với môn học trong quá khứ.
Bạn đã làm gì trong tiết học?|What did you do in class?|Sau “did” dùng động từ nguyên mẫu “do”.
Tôi đã đọc một đoạn văn ngắn.|I read a short passage.|“Read” có cùng cách viết ở hiện tại và quá khứ, nhưng phát âm khác.
Giáo viên có đặt câu hỏi không?|Did the teacher ask any questions?|“Did” tạo câu hỏi quá khứ; “any” thường dùng trong câu hỏi.
Có, cô ấy đã hỏi ba câu.|Yes, she asked three questions.|“Asked” là quá khứ của “ask”; “three questions” là ba câu.
Bạn có trả lời được không?|Could you answer them?|“Could” hỏi khả năng trong tình huống đã qua; “them” thay cho câu hỏi.
Có, tôi đã giơ tay.|Yes, I raised my hand.|“Raised” là quá khứ của “raise”; “my hand” là tay tôi.
Sau tiết tiếng Anh, bạn học gì?|What did you study after English?|“After English” chỉ thời điểm sau tiết tiếng Anh.
Tôi đã học môn Toán.|I studied math.|“Studied” là quá khứ của “study”.
Trong giờ nghỉ, bạn làm gì?|What did you do during the break?|“During the break” chỉ trong giờ nghỉ.
Tôi đã chơi với bạn ở sân trường.|I played with my friends in the schoolyard.|“Played” là quá khứ của “play”; “in the schoolyard” chỉ nơi chơi.
Bạn có ăn trưa ở trường không?|Did you have lunch at school?|“Did you have” hỏi việc ăn trưa trong quá khứ.
Có, tôi ăn trưa ở căng tin.|Yes, I had lunch in the cafeteria.|“Had” là quá khứ của “have”; “in” chỉ nơi ăn.
Tiết học buổi chiều có vui không?|Was the afternoon class fun?|“Was” đứng đầu câu hỏi về một tiết đã qua.
Có, chúng tôi đã vẽ tranh.|Yes, we drew pictures.|“Drew” là quá khứ của “draw”.
Bạn ra về lúc mấy giờ?|What time did you leave school?|“Did you leave” hỏi thời điểm rời trường trong quá khứ.
Tôi ra về lúc ba giờ và làm bài tập ở nhà.|I left at three and did my homework at home.|“Left” và “did” là hai động từ quá khứ nối bằng “and”.
''',
    "a1-13-01": '''
Mẹ tôi là giáo viên.|My mother is a teacher.|“A teacher” là một nghề đếm được, cần mạo từ “a”.
Giáo viên dạy học sinh.|Teachers teach students.|Danh từ số nhiều nói chung về nghề; “teach” là dạy.
Bố tôi là bác sĩ.|My father is a doctor.|“A doctor” chỉ nghề bác sĩ của bố.
Bác sĩ chăm sóc người bệnh.|Doctors take care of sick people.|“Take care of” nghĩa là chăm sóc.
Cô tôi là y tá.|My aunt is a nurse.|“A nurse” là y tá; “a” đứng trước danh từ số ít.
Y tá làm việc ở bệnh viện.|Nurses work in hospitals.|“Nurses” số nhiều nói chung; “in hospitals” chỉ nơi làm việc.
Chú tôi là đầu bếp.|My uncle is a chef.|“A chef” là đầu bếp chuyên nghiệp.
Đầu bếp nấu món ăn.|Chefs cook food.|“Chefs” số nhiều; “cook” là nấu.
Anh tôi là tài xế xe buýt.|My older brother is a bus driver.|“Bus driver” là tài xế xe buýt.
Tài xế xe buýt đưa mọi người đến nơi.|Bus drivers take people to places.|“Take people to” nghĩa là đưa người đến địa điểm.
Chị tôi là nhân viên bán hàng.|My older sister is a shop assistant.|“Shop assistant” là nhân viên hỗ trợ bán hàng trong cửa hàng.
Nhân viên bán hàng giúp khách.|Shop assistants help customers.|“Help customers” là giúp khách hàng.
Bạn tôi muốn làm lính cứu hỏa.|My friend wants to be a firefighter.|“Wants to be” diễn tả nghề muốn làm; “firefighter” là lính cứu hỏa.
Lính cứu hỏa dập lửa.|Firefighters put out fires.|“Put out fires” nghĩa là dập các đám cháy.
Ông tôi từng là nông dân.|My grandfather was a farmer.|“Was” là quá khứ của “is”; “farmer” là nông dân.
Nông dân trồng rau.|Farmers grow vegetables.|“Grow vegetables” là trồng rau; “farmers” nói chung.
Cô ấy là cảnh sát.|She is a police officer.|“Police officer” là cảnh sát; cần mạo từ “a”.
Cảnh sát giúp giữ an toàn cho mọi người.|Police officers help keep people safe.|“Help keep ... safe” nghĩa là giúp giữ an toàn.
Anh ấy là thợ làm bánh.|He is a baker.|“Baker” là thợ làm bánh mì hoặc bánh ngọt.
Thợ làm bánh làm bánh mì mỗi sáng.|Bakers make bread every morning.|“Every morning” chỉ thói quen; “bread” không đếm được.
''',
    "a1-13-02": '''
Mẹ bạn làm nghề gì?|What does your mother do?|“What does ... do?” là cách hỏi nghề nghiệp thông dụng.
Mẹ tôi là giáo viên.|My mother is a teacher.|“A teacher” nêu nghề của mẹ; “is” đi với chủ ngữ số ít.
Bố bạn làm nghề gì?|What does your father do?|“Does” đi với “your father”; “do” cuối là động từ chính.
Bố tôi là bác sĩ.|My father is a doctor.|“A doctor” chỉ nghề bác sĩ.
Chị của Lan làm nghề gì?|What does Lan's sister do?|“Lan's” chỉ sở hữu; “does” tạo câu hỏi với chủ ngữ số ít.
Chị ấy là y tá.|She is a nurse.|“A nurse” là một y tá; nghề số ít cần “a”.
Chú bạn làm việc ở đâu?|Where does your uncle work?|“Where” hỏi nơi làm việc; sau “does” dùng “work”.
Chú tôi làm việc trong nhà hàng.|My uncle works in a restaurant.|“Works” đi với chủ ngữ số ít; “in a restaurant” chỉ địa điểm.
Chú ấy có phải đầu bếp không?|Is he a chef?|Đảo “is” để hỏi nghề; “a chef” là đầu bếp.
Đúng, chú ấy là đầu bếp.|Yes, he is a chef.|“Yes” xác nhận; “a chef” nêu nghề.
Anh trai bạn có phải là tài xế không?|Is your older brother a driver?|“Is ... a driver?” hỏi một người làm nghề tài xế không.
Không, anh ấy là thợ làm bánh.|No, he's a baker.|“He's” là “he is”; “a baker” là thợ làm bánh.
Ai là lính cứu hỏa trong gia đình bạn?|Who is a firefighter in your family?|“Who” hỏi người; “in your family” giới hạn trong gia đình.
Anh họ của tôi là lính cứu hỏa.|My cousin is a firefighter.|“A firefighter” là nghề lính cứu hỏa.
Bà của Bình từng làm nghề gì?|What did Binh's grandmother do?|“Did ... do” hỏi nghề trong quá khứ.
Bà ấy từng là nông dân.|She was a farmer.|“Was” nói nghề của bà trong quá khứ.
Bạn muốn làm nghề gì?|What do you want to be?|“Want to be” hỏi nghề mong muốn trong tương lai.
Tôi muốn làm bác sĩ thú y.|I want to be a veterinarian.|“Veterinarian” là bác sĩ thú y; “a” đứng trước tên nghề số ít.
Bạn của bạn muốn làm nghề gì?|What does your friend want to be?|“Does” tạo câu hỏi với “friend” số ít; “want” giữ nguyên dạng.
Bạn ấy muốn làm giáo viên.|My friend wants to be a teacher.|“Wants” thêm “s” với chủ ngữ số ít; “to be” chỉ nghề tương lai.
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
