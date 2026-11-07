import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-04-12": '''
Hãy đọc tin nhắn giữa Linh và Dũng.|Read the messages between Linh and Dung.|“Between” chỉ cuộc trao đổi giữa hai người.
Linh rủ Dũng đi chơi cầu lông chiều thứ Ba.|Linh invites Dung to play badminton on Tuesday afternoon.|“Invites ... to play” là rủ ai chơi; “on” chỉ ngày.
Linh muốn gặp lúc bốn giờ tại sân trường.|Linh wants to meet at four at the school court.|Hai “at” lần lượt chỉ giờ và địa điểm.
Dũng cảm ơn Linh vì lời mời.|Dung thanks Linh for the invitation.|“Thanks ... for” là cảm ơn ai về điều gì.
Nhưng cậu ấy không thể đến vào thứ Ba.|But he can't come on Tuesday.|“But” nêu trở ngại; “can't” là không thể.
Dũng phải đưa em trai đi khám răng.|Dung has to take his younger brother to the dentist.|“Has to” là phải; “take ... to” là đưa ai đến nơi.
Cậu ấy xin lỗi vì không tham gia được.|He apologizes because he can't join her.|“Apologizes” là xin lỗi; “because” nêu lý do.
Linh nói cô ấy hiểu và hỏi về ngày khác.|Linh says she understands and asks about another day.|“Another day” nghĩa là ngày khác.
Dũng đề xuất chiều thứ Tư.|Dung suggests Wednesday afternoon.|“Suggests” nghĩa là đề xuất; sau đó có thể là cụm thời gian.
Linh đã có lớp học vẽ vào thứ Tư.|Linh has an art class on Wednesday.|“Has an art class” là có lịch học vẽ.
Cô ấy hỏi Dũng có rảnh chiều thứ Năm không.|She asks if Dung is free on Thursday afternoon.|“Asks if” dẫn câu hỏi có hoặc không.
Dũng rảnh sau ba giờ vào thứ Năm.|Dung is free after three on Thursday.|“After three” chỉ thời điểm bắt đầu rảnh.
Họ quyết định gặp lúc bốn giờ ba mươi.|They decide to meet at four thirty.|“Decide to meet” là quyết định giờ gặp.
Sân trường bận, nên họ chọn sân ở công viên.|The school court is busy, so they choose the one in the park.|“So” nêu kết quả; “the one” thay cho sân cầu lông.
Linh gửi cho Dũng địa chỉ công viên.|Linh sends Dung the park's address.|“Sends someone something” là gửi thông tin cho ai.
Dũng nói cậu ấy biết đường đến đó.|Dung says he knows how to get there.|“How to get there” nghĩa là đường đi đến nơi đó.
Linh sẽ mang theo vợt của mình.|Linh will bring her own racket.|“Her own” nhấn mạnh vợt của cô ấy.
Dũng sẽ mang theo cầu.|Dung will bring the shuttlecocks.|“Shuttlecocks” là những quả cầu lông.
Hai bạn xác nhận lại giờ hẹn trước khi kết thúc tin nhắn.|They confirm the time before ending the conversation.|“Confirm” là xác nhận; “before” chỉ thứ tự.
Việc đổi ngày giúp cả hai tham gia được.|Changing the day makes it possible for both of them to play.|Cụm “Changing the day” làm chủ ngữ; “both” là cả hai.
''',
    "a2-04-13": '''
Chúng ta gặp nhau ở quán cà phê nào?|Which café shall we meet at?|“Which café” hỏi chọn quán cụ thể; “shall we” bàn kế hoạch chung.
Quán cạnh bưu điện có được không?|How about the café next to the post office?|“How about” gợi ý; “next to” là sát bên.
Tôi chưa từng đến quán đó.|I've never been to that café.|“Have never been to” nói trải nghiệm chưa có.
Quán có biển hiệu màu vàng.|It has a yellow sign.|“Has” đi với “it” số ít; “sign” là biển hiệu.
Bưu điện ở góc đường Lê Lợi phải không?|The post office is on the corner of Le Loi Street, right?|“On the corner of” chỉ vị trí góc đường; “right?” xin xác nhận.
Đúng, quán nằm ngay bên cạnh.|Yes, the café is right next door.|“Right next door” nghĩa là ngay bên cạnh.
Chúng ta gặp bên trong hay bên ngoài?|Shall we meet inside or outside?|“Inside or outside” nêu hai vị trí để chọn.
Hãy gặp ngoài cửa trước.|Let's meet by the front door.|“Let's” đề nghị; “by” là cạnh cửa.
Bạn đến bằng xe buýt à?|Are you coming by bus?|“Are you coming” hỏi cách di chuyển theo kế hoạch.
Có, tôi sẽ xuống ở trạm bưu điện.|Yes, I'll get off at the post office stop.|“Get off” là xuống xe; “at” chỉ trạm.
Từ trạm đi bộ đến quán mất bao lâu?|How long is the walk from the stop to the café?|“How long” hỏi thời lượng; “from ... to” chỉ hai điểm.
Chỉ mất khoảng hai phút.|It only takes about two minutes.|“Takes” nói thời gian cần; “only about” là chỉ khoảng.
Chúng ta gặp lúc ba giờ chiều thứ Sáu nhé?|We're meeting at three on Friday afternoon, right?|“Right?” dùng để xác nhận thông tin vừa nêu.
Đúng, ba giờ chiều thứ Sáu.|Yes, three o'clock on Friday afternoon.|“On” đi với ngày; nhắc lại giờ để xác nhận.
Bạn có mang theo tài liệu của nhóm không?|Are you bringing the group papers?|“Are you bringing” hỏi thứ sẽ mang đến cuộc hẹn.
Có, tôi sẽ để chúng trong cặp.|Yes, I'll put them in my bag.|“Them” thay cho tài liệu; “in my bag” là trong cặp.
Tôi sẽ mang máy tính xách tay.|I'll bring my laptop.|“Bring” là mang theo; “laptop” là máy tính xách tay.
Nếu một người đến muộn thì sao?|What if one of us is late?|“What if” hỏi cách xử lý tình huống có thể xảy ra.
Người đến muộn sẽ nhắn cho người kia.|Whoever is late will text the other person.|“Whoever is late” là người nào đến muộn.
Tốt, vậy giờ và chỗ gặp đều đã rõ.|Good, so the time and place are clear.|“So” tóm lại; “time and place” là giờ và nơi.
''',
    "a2-04-14": '''
Tôi đã hẹn gặp Mai vào sáng Chủ nhật.|I arranged to meet Mai on Sunday morning.|“Arranged to meet” là đã hẹn gặp; “on” đi với ngày.
Chúng tôi định cùng làm bài tập ở thư viện.|We planned to do our homework together at the library.|“Planned to” nói kế hoạch đã định; “at” chỉ nơi.
Tối thứ Bảy, mẹ nhờ tôi giúp dọn nhà.|On Saturday evening, my mother asked me to help clean the house.|“Asked me to help” là nhờ tôi giúp.
Tôi biết sáng Chủ nhật mình không thể đi sớm.|I knew I couldn't leave early on Sunday morning.|“Couldn't” nói không thể; “leave early” là đi sớm.
Tôi nhắn cho Mai để xin đổi giờ hẹn.|I texted Mai to ask for a later meeting time.|“To ask for” nêu mục đích nhắn tin.
Tôi xin lỗi vì đã báo sát giờ.|I apologized for the late notice.|“Late notice” là thông báo gần sát thời điểm hẹn.
Tôi đề nghị gặp lúc mười một giờ thay vì chín giờ.|I suggested meeting at eleven instead of nine.|Sau “suggested” dùng động từ thêm “-ing”; “instead of” là thay vì.
Mai đồng ý vì bạn ấy cũng bận buổi sáng.|Mai agreed because she was busy that morning too.|“Because” nêu lý do; “too” là cũng.
Tôi cập nhật giờ hẹn trong lịch điện thoại.|I changed the meeting time in my phone calendar.|“Changed the meeting time” là đổi giờ hẹn.
Sáng hôm sau, tôi giúp mẹ xếp lại sách.|The next morning, I helped my mother put the books away.|“The next morning” là sáng hôm sau; “put ... away” là cất.
Tôi rời nhà lúc mười giờ ba mươi.|I left home at ten thirty.|“Left” là quá khứ của “leave”; “at” chỉ giờ.
Đường đến thư viện đông xe hơn tôi nghĩ.|The traffic on the way to the library was heavier than I expected.|“Heavier than” so sánh mức độ đông xe; “on the way” là trên đường.
Xe buýt dừng lâu vì đường đang sửa.|The bus stopped for a while because of roadworks.|“Because of” đứng trước danh từ; “roadworks” là công trình sửa đường.
Tôi biết mình sẽ đến muộn vài phút.|I knew I would be a few minutes late.|“Would be” nói điều sắp xảy ra nhìn từ lúc đó.
Tôi nhắn cho Mai khi vẫn còn trên xe.|I texted Mai while I was still on the bus.|“While” chỉ lúc đang ở trên xe; “still” là vẫn.
Tôi giải thích rằng xe buýt bị chậm do sửa đường.|I explained that the bus was delayed by roadworks.|“Was delayed by” nghĩa là bị chậm do nguyên nhân nào.
Mai nói bạn ấy sẽ chờ ở khu đọc sách.|Mai said she would wait in the reading area.|“Would wait” thuật lại lời Mai nói; “reading area” là khu đọc sách.
Tôi đến thư viện lúc mười một giờ mười.|I got to the library at ten past eleven.|“Ten past eleven” là mười một giờ mười.
Tôi xin lỗi lần nữa và cảm ơn Mai đã đợi.|I apologized again and thanked Mai for waiting.|Sau “thanked ... for” dùng động từ thêm “-ing”.
Sau đó chúng tôi làm bài tập cùng nhau.|After that, we did our homework together.|“After that” chỉ việc kế tiếp; “did” là quá khứ của “do”.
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
