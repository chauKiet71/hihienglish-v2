import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-03-15": '''
Tôi đã hẹn gặp Phúc ở thư viện vào sáng thứ Bảy.|I arranged to meet Phuc at the library on Saturday morning.|“Arranged to meet” là đã hẹn gặp; “at” chỉ địa điểm.
Nhưng sáng nay thư viện báo sẽ đóng cửa để sửa chữa.|But this morning, the library said it would close for repairs.|“But” nêu thay đổi; “for repairs” là để sửa chữa.
Tôi cần nhắn cho Phúc trước khi bạn ấy lên đường.|I need to message Phuc before he leaves home.|“Before” chỉ thời điểm cần nhắn; “message” là nhắn tin.
Tôi viết: “Chào Phúc, thư viện sẽ đóng cửa thứ Bảy.”|I wrote, “Hi Phuc, the library will be closed on Saturday.”|“Will be closed” nói nơi đó sẽ không mở cửa.
Tôi xin lỗi vì kế hoạch phải thay đổi.|I apologized because our plan had to change.|“Apologized” là đã xin lỗi; “had to” là buộc phải.
Tôi đề nghị gặp ở quán cà phê gần trường.|I suggested meeting at the café near school.|Sau “suggested” dùng động từ thêm “-ing”.
Quán đó mở cửa từ tám giờ sáng.|The café opens at eight in the morning.|“Opens” diễn tả giờ mở cửa theo lịch.
Chúng tôi vẫn có thể cùng làm bài tập ở đó.|We can still do our homework together there.|“Still” nghĩa là vẫn; “there” chỉ quán cà phê.
Phúc hỏi quán có yên tĩnh không.|Phuc asked if the café was quiet.|“Asked if” thuật lại câu hỏi có hoặc không.
Tôi nói buổi sáng quán không quá đông.|I said it wasn't too crowded in the morning.|“Wasn't too crowded” là không quá đông.
Phúc đồng ý với địa điểm mới.|Phuc agreed to the new place.|“Agreed to” diễn tả chấp nhận đề xuất.
Nhưng bạn ấy chỉ đến được sau chín giờ.|But he couldn't get there until after nine.|“Couldn't ... until” nghĩa là phải sau chín giờ mới đến được.
Tôi trả lời: “Chín giờ rưỡi có ổn không?”|I replied, “Would nine thirty work for you?”|“Would ... work for you?” hỏi giờ có phù hợp không.
Phúc nhắn: “Được, mình sẽ đến đúng giờ.”|Phuc texted, “Yes, I'll be there on time.”|“On time” nghĩa là đúng giờ; “texted” là đã nhắn.
Tôi cập nhật cuộc hẹn trên điện thoại.|I updated the appointment on my phone.|“Updated” là cập nhật; “appointment” là cuộc hẹn.
Tôi cũng ghi lại địa chỉ quán cho Phúc.|I also wrote down the café's address for Phuc.|“Wrote down” là ghi lại; “café's” chỉ sở hữu.
Chiều thứ Bảy, tôi sẽ đi thăm bà.|On Saturday afternoon, I'm going to visit my grandmother.|“Be going to” nói kế hoạch đã định cho chiều thứ Bảy.
Chủ nhật, tôi dự định nghỉ ngơi ở nhà.|On Sunday, I plan to rest at home.|“Plan to” nói dự định; “at home” chỉ nơi.
Kế hoạch cuối tuần đã thay đổi một chút nhưng vẫn ổn.|My weekend plan changed a little, but it still works.|“But” nối thay đổi với kết quả vẫn phù hợp.
Nhắn tin sớm giúp cả hai tránh đi nhầm nơi.|Messaging early helped us avoid going to the wrong place.|“Helped us avoid” là giúp tránh; “wrong place” là nhầm chỗ.
''',
    "a2-04-01": '''
Bạn có muốn dùng bữa tối với gia đình tôi không?|Would you like to have dinner with my family?|“Would you like to” dùng để mời lịch sự.
Chúng tôi sẽ ăn lúc bảy giờ tối thứ Sáu.|We're having dinner at seven on Friday evening.|“Are having” diễn tả cuộc hẹn đã sắp xếp.
Tôi rất vui nếu bạn có thể đến.|I'd be happy if you could come.|“I'd be happy if” là cách nói lời mời nhẹ nhàng.
Bạn có muốn ghé nhà tôi chiều mai không?|Would you like to come over tomorrow afternoon?|“Come over” là ghé nhà người nói.
Chúng ta có thể cùng làm bánh.|We could bake together.|“Could” gợi ý hoạt động; “together” là cùng nhau.
Bạn có muốn tham gia câu lạc bộ sách tuần này không?|Would you like to join the book club this week?|“Join” là tham gia; “this week” chỉ tuần này.
Buổi gặp bắt đầu lúc sáu giờ.|The meeting starts at six.|Thì hiện tại nói giờ bắt đầu theo lịch.
Bạn có muốn đi xem phim cùng tôi tối thứ Bảy không?|Would you like to go to the cinema with me on Saturday evening?|“Would you like to” mở lời mời lịch sự; “with me” là cùng tôi.
Chúng ta có thể chọn phim cùng nhau.|We can choose the movie together.|“Can” nêu khả năng cùng quyết định.
Nếu bạn rảnh, hãy đến xem buổi biểu diễn của tôi.|If you're free, please come to my performance.|“If” nêu điều kiện; “please” làm lời mời lịch sự.
Buổi biểu diễn ở hội trường trường học.|The performance is in the school hall.|“In” chỉ không gian bên trong hội trường.
Tôi muốn mời bạn cùng đi thăm bảo tàng.|I'd like to invite you to visit the museum with me.|“I'd like to invite” là cách mời lịch sự.
Chúng ta có thể đi vào Chủ nhật này.|We could go this Sunday.|“Could” gợi ý thời điểm; “this Sunday” là Chủ nhật này.
Bạn có muốn uống cà phê sau giờ học không?|Would you like to get coffee after class?|“Get coffee” là đi uống cà phê; “after class” chỉ thời điểm.
Tôi biết một quán nhỏ gần trường.|I know a small café near school.|“Near school” bổ nghĩa vị trí của quán.
Bạn có muốn đi dạo với tôi không?|Would you like to take a walk with me?|“Take a walk” là đi dạo; mẫu “would you like” dùng để mời.
Chúng ta có thể gặp ở cổng công viên.|We could meet at the park gate.|“Could” đề xuất; “at” chỉ điểm gặp.
Tôi hiểu nếu cuối tuần này bạn đã có kế hoạch.|I understand if you already have plans this weekend.|“Already have plans” nghĩa là đã có lịch trước.
Nếu muốn đi, hãy cho tôi biết trước tối thứ Năm.|If you'd like to come, please let me know by Thursday evening.|“By Thursday evening” là chậm nhất tối thứ Năm.
Tôi mong được gặp bạn nếu bạn sắp xếp được.|I hope to see you if you can make it.|“Can make it” nghĩa là có thể đến được cuộc hẹn.
''',
    "a2-04-02": '''
Cảm ơn bạn đã mời tôi đến dự tiệc.|Thank you for inviting me to the party.|Sau “thank you for” dùng động từ thêm “-ing”.
Tôi rất vui được đến.|I'd be happy to come.|“I'd be happy to” là lời nhận mời lịch sự.
Tối thứ Bảy hoàn toàn phù hợp với tôi.|Saturday evening works perfectly for me.|“Works for me” nghĩa là phù hợp với lịch của tôi.
Tôi sẽ có mặt lúc sáu giờ.|I'll be there at six.|“I'll be there” xác nhận sẽ đến; “at” chỉ giờ.
Tôi có thể mang món tráng miệng không?|Can I bring a dessert?|“Can I” hỏi có thể đóng góp gì; “dessert” là món tráng miệng.
Cảm ơn bạn đã rủ tôi đi xem phim.|Thanks for asking me to go to the cinema.|“Thanks for” theo sau bởi động từ thêm “-ing”.
Nghe rất thú vị, tôi muốn đi.|That sounds fun. I'd love to go.|“I'd love to” diễn tả sự hào hứng nhận lời.
Phim bắt đầu lúc mấy giờ?|What time does the movie start?|Sau “does” dùng động từ nguyên mẫu “start”.
Tôi sẽ mua vé của mình trước.|I'll buy my ticket in advance.|“In advance” nghĩa là mua trước.
Cảm ơn, tôi sẽ gặp bạn ở rạp.|Thanks. I'll meet you at the cinema.|“Meet you at” là gặp tại một địa điểm.
Lời mời đến buổi dã ngoại thật hay.|The picnic invitation sounds lovely.|“Sounds lovely” là nghe rất hấp dẫn.
Tôi rảnh sáng Chủ nhật nên sẽ đi.|I'm free on Sunday morning, so I'll come.|“So” nối thời gian rảnh với quyết định tham gia.
Chúng ta gặp nhau ở đâu?|Where shall we meet?|“Where” hỏi địa điểm; “shall we” hỏi kế hoạch chung.
Tôi sẽ mang nước và trái cây.|I'll bring water and fruit.|“I'll bring” nhận phần chuẩn bị đồ.
Tôi rất mong được gặp mọi người.|I'm looking forward to seeing everyone.|Sau “look forward to” dùng động từ thêm “-ing”.
Tôi rất vui khi bạn mời tôi tham gia lớp vẽ.|I'm glad you invited me to the art class.|“Invited me to” là mời tham gia; “glad” là vui.
Tôi muốn thử vẽ màu nước.|I'd like to try watercolor painting.|“I'd like to” diễn tả mong muốn; “watercolor painting” là vẽ màu nước.
Tôi sẽ đến vào thứ Tư tuần sau.|I'll come next Wednesday.|“Next Wednesday” chỉ thứ Tư tuần sau, không cần “on”.
Bạn có thể cho tôi biết cần mang gì không?|Could you tell me what I need to bring?|“Could you” hỏi lịch sự; “what I need to bring” là cần mang gì.
Cảm ơn lần nữa, tôi sẽ có mặt đúng giờ.|Thanks again. I'll be there on time.|“On time” nghĩa là đúng giờ; “thanks again” là cảm ơn lần nữa.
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
    path = Path(__file__).resolve().parents[1] / "content" / "lessons" / lessons[lesson_id]["level"].lower() / f"{lesson_id}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(lesson_id, len(rows))
