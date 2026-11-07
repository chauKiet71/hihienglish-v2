import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-05-09": '''
Tôi muốn kể về bạn tôi.|I want to tell you about my friend.|“Want to + động từ nguyên mẫu” diễn tả mong muốn; “tell you about” là kể cho bạn về.
Bạn ấy tên là Hà.|Her name is Ha.|“Her” chỉ bạn nữ; “her name” là chủ ngữ số ít nên dùng “is”.
Chúng tôi gặp nhau ở lớp.|We met in class.|“Met” là quá khứ của “meet”, kể lần đầu gặp nhau.
Hà mười bốn tuổi.|Ha is fourteen years old.|Tuổi dùng mẫu “be + số tuổi + years old”.
Bạn ấy sống gần trường.|She lives near the school.|“She” làm động từ “live” thêm “s”; “near” là gần.
Bạn ấy có mái tóc ngắn.|She has short hair.|“Hair” thường không đếm được khi nói chung; “short” đứng trước “hair”.
Bạn ấy có đôi mắt nâu.|She has brown eyes.|“Eyes” ở dạng số nhiều; “brown” chỉ màu mắt.
Hà rất vui tính.|Ha is very funny.|“Very” đứng trước tính từ “funny” để tăng mức độ.
Bạn ấy cũng tốt bụng.|She is kind too.|“Too” ở cuối câu diễn đạt ý “cũng”.
Hà thích vẽ.|Ha likes drawing.|Chủ ngữ số ít làm “like” thêm “s”; “drawing” là hoạt động.
Bạn ấy vẽ những con vật.|She draws animals.|“Draws” đi với “she”; “animals” là các con vật nói chung.
Tôi thích xem tranh của bạn ấy.|I like looking at her pictures.|“Look at” là nhìn; sau “like” dùng dạng “-ing”.
Chúng tôi thường ngồi cạnh nhau.|We often sit next to each other.|“Often” chỉ tần suất; “next to each other” là cạnh nhau.
Hà giúp tôi làm bài tập.|Ha helps me with my homework.|“Helps” đi với tên riêng số ít; “with my homework” nêu việc được giúp.
Tôi giúp Hà học tiếng Anh.|I help Ha study English.|Sau “help + người” có thể dùng động từ nguyên mẫu “study”.
Chúng tôi chơi cùng nhau vào cuối tuần.|We play together on weekends.|“On weekends” chỉ thói quen vào các cuối tuần.
Đôi khi chúng tôi đi công viên.|We sometimes go to the park.|“Sometimes” đứng trước động từ thường “go”.
Hà luôn lắng nghe tôi.|Ha always listens to me.|“Listen” đi với “to”; tên riêng số ít làm “listen” thêm “s”.
Tôi có thể tin tưởng bạn ấy.|I can trust her.|Sau “can” dùng động từ nguyên mẫu “trust”; “her” là tân ngữ.
Tôi rất vui vì Hà là bạn tôi.|I'm glad Ha is my friend.|“I'm glad” diễn tả niềm vui; mệnh đề sau nêu lý do.
''',
    "a1-05-10": '''
Chào Mai, bạn khỏe không?|Hi Mai, how are you?|“Hi” là lời chào thân mật; “how are you?” hỏi thăm bạn.
Hôm nay bạn có rảnh không?|Are you free today?|Câu hỏi với “be” đặt “are” trước “you”; “today” chỉ hôm nay.
Mình muốn gặp bạn sau giờ học.|I'd like to see you after school.|“I'd like to” diễn tả mong muốn lịch sự; “after school” là sau giờ học.
Chúng ta đi thư viện nhé.|Let's go to the library.|“Let's + động từ nguyên mẫu” là lời đề nghị cùng đi.
Mình sẽ đợi bạn ở cổng trường.|I'll wait for you at the school gate.|“I'll” là “I will”; “wait for” nghĩa là đợi ai.
Mình đến lúc bốn giờ.|I'll be there at four o'clock.|“I'll be there” nói sẽ có mặt; “at” dùng với giờ.
Nếu bạn bận, hãy nhắn cho mình.|If you're busy, text me.|“If” nêu điều kiện; “text me” là câu mệnh lệnh nhắn tin cho tôi.
Mình có một quyển sách cho bạn.|I have a book for you.|“A book” là một quyển sách; “for you” chỉ người nhận.
Quyển sách đó rất hay.|The book is very good.|“The book” chỉ quyển vừa nói; “very” tăng mức độ của “good”.
Cảm ơn bạn đã cho mình mượn bút.|Thanks for lending me your pen.|Sau “for” dùng “lending”; “lend me your pen” là cho tôi mượn bút.
Mình sẽ trả bút vào ngày mai.|I'll return the pen tomorrow.|“I'll” là “I will”; “tomorrow” không cần giới từ.
Chúc bạn may mắn với bài kiểm tra!|Good luck with your test!|“Good luck with” là lời chúc may mắn với một việc cụ thể.
Bạn làm được mà!|You can do it!|“Can” diễn tả khả năng; sau “can” dùng “do” nguyên mẫu.
Hôm nay mình không khỏe.|I'm not feeling well today.|“Not feeling well” là cách nói tự nhiên khi cảm thấy không khỏe.
Mình sẽ nghỉ ở nhà.|I'll stay home.|“Stay home” nghĩa là ở nhà; “I'll” nói quyết định sắp tới.
Bạn gửi bài tập cho mình được không?|Can you send me the homework?|Sau “can” dùng “send” nguyên mẫu; “me” là người nhận.
Cảm ơn bạn đã giúp mình.|Thank you for helping me.|Sau giới từ “for”, động từ “help” dùng dạng “-ing”.
Hẹn gặp bạn vào thứ Hai.|See you on Monday.|“On” dùng trước thứ trong tuần; “see you” là lời chào khi hẹn gặp.
Hãy giữ liên lạc nhé.|Keep in touch.|“Keep in touch” là cụm cố định nghĩa là tiếp tục liên lạc.
Bạn của bạn, Lan.|Your friend, Lan.|“Your friend” là cách ký tên thân mật trong lời nhắn; “your” chỉ người nhận.
''',
    "a1-05-11": '''
Người nói đang giới thiệu ai?|Who is the speaker introducing?|“Who” hỏi người; hiện tại tiếp diễn “is ... introducing” nói hành động đang diễn ra.
Người nói đang giới thiệu bạn mình.|The speaker is introducing her friend.|“Is introducing” là hiện tại tiếp diễn; “her friend” là người được giới thiệu.
Bạn của cô ấy tên là gì?|What is her friend's name?|Dấu sở hữu “'s” sau “friend” chỉ tên của bạn.
Bạn ấy tên là Linh.|Her name is Linh.|“Her name” số ít nên đi với “is”.
Người nói cho biết Linh rất thân thiện.|The speaker says Linh is very friendly.|“Says” đi với chủ ngữ số ít; mệnh đề sau nêu thông tin.
Linh sống ở đâu?|Where does Linh live?|Tên riêng số ít nên câu hỏi hiện tại đơn dùng “does”.
Linh sống gần trường.|Linh lives near the school.|“Lives” đi với tên riêng số ít; “near” là gần.
Linh có thích đọc sách không?|Does Linh like reading books?|Sau “does” dùng “like” nguyên mẫu; “reading” là hoạt động.
Có, bạn ấy thích đọc sách.|Yes, she likes reading books.|“She” làm “like” thêm “s”; “yes” xác nhận.
Họ gặp nhau ở đâu?|Where did they meet?|“Did” hỏi về sự kiện đã qua; sau “did” dùng “meet” nguyên mẫu.
Họ gặp nhau ở lớp.|They met in class.|“Met” là quá khứ của “meet”; “in class” chỉ bối cảnh.
Người bạn mới tên là gì?|What is the new friend's name?|“New friend's” là sở hữu cách; “name” số ít dùng “is”.
Bạn ấy tên là Ben.|His name is Ben.|“His” chỉ bạn nam; “his name” đi với “is”.
Ben được đánh vần thế nào?|How do you spell Ben?|“How” hỏi cách đánh vần; câu hỏi với “you” dùng “do”.
Ben được viết là B-E-N.|Ben is spelled B-E-N.|“Is spelled” diễn tả thứ tự các chữ cái trong tên.
Người bạn mới có biệt danh không?|Does the new friend have a nickname?|“The new friend” số ít nên câu hỏi dùng “does”.
Có, mọi người gọi bạn ấy là Benny.|Yes, people call him Benny.|“People” là chủ ngữ số nhiều nên dùng “call”; “him” là tân ngữ.
Người nói đã nghe rõ tên chưa?|Did the speaker hear the name clearly?|“Did” tạo câu hỏi quá khứ; sau “did” dùng “hear”.
Chưa, người nói đã hỏi lại.|No, the speaker asked again.|“Asked” là quá khứ của “ask”; “again” nghĩa là thêm một lần.
Hãy chọn tên bạn vừa nghe.|Choose the name you heard.|Câu mệnh lệnh bắt đầu bằng “Choose”; “you heard” xác định tên cần chọn.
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
