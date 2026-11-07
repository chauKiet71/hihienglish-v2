import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-04-06": '''
Tôi muốn xác nhận cuộc hẹn chiều mai.|I'd like to confirm our meeting tomorrow afternoon.|“I'd like to” nói mong muốn lịch sự; “confirm” là xác nhận.
Chúng ta vẫn gặp nhau lúc bốn giờ phải không?|We're still meeting at four, right?|“Still” hỏi kế hoạch còn giữ nguyên; “right?” xin xác nhận.
Đúng, bốn giờ chiều thứ Năm.|Yes, four o'clock on Thursday afternoon.|“On” đi với thứ; “four o'clock” là giờ hẹn.
Địa điểm vẫn là cổng thư viện chứ?|Is the meeting place still the library entrance?|“Still” hỏi địa điểm có giữ nguyên không.
Đúng, tôi sẽ đợi bên ngoài cổng chính.|Yes, I'll wait outside the main entrance.|“Outside” chỉ phía ngoài; “I'll wait” là sẽ đợi.
Bạn có thể gửi lại địa chỉ cho tôi không?|Could you send me the address again?|“Could you” nhờ lịch sự; “again” là gửi lại.
Tôi vừa gửi vị trí qua tin nhắn.|I just sent you the location in a message.|“Just sent” là vừa gửi; “location” là vị trí.
Cảm ơn, tôi đã nhận được rồi.|Thanks, I got it.|“Got it” trong ngữ cảnh này là đã nhận được.
Chúng ta cần mang theo gì?|What do we need to bring?|“Need to bring” hỏi những đồ cần mang.
Hãy mang thẻ thư viện và một quyển sổ.|Please bring your library card and a notebook.|“Please bring” là lời nhắc lịch sự; “library card” là thẻ thư viện.
Buổi học sẽ kéo dài bao lâu?|How long will the study session last?|“How long” hỏi thời lượng; “last” là kéo dài.
Chúng ta sẽ học khoảng một tiếng rưỡi.|We'll study for about an hour and a half.|“For” chỉ thời lượng; “about” nghĩa là khoảng.
Sau đó chúng ta có thể nghỉ và uống nước.|After that, we can take a break and have a drink.|“After that” nối bước tiếp theo; “take a break” là nghỉ.
Tôi sẽ có mặt trước giờ hẹn năm phút.|I'll be there five minutes early.|“Five minutes early” nghĩa là sớm năm phút.
Nếu bạn đến trước, hãy nhắn cho tôi.|If you arrive first, please text me.|“If” nêu tình huống; “text me” là nhắn cho tôi.
Tôi sẽ kiểm tra điện thoại trên đường đi.|I'll check my phone on the way.|“On the way” là trên đường; “I'll check” là sẽ kiểm tra.
Vậy là giờ và nơi gặp đã rõ.|So the time and place are clear.|“So” tóm lại kết quả; “clear” là rõ ràng.
Tôi sẽ ghi cuộc hẹn vào lịch.|I'll put the meeting in my calendar.|“Put ... in my calendar” là ghi lịch hẹn.
Cảm ơn bạn đã xác nhận lại.|Thanks for confirming.|Sau “thanks for” dùng động từ thêm “-ing”.
Hẹn gặp bạn chiều mai.|See you tomorrow afternoon.|“See you” dùng để kết thúc cuộc trao đổi hẹn gặp.
''',
    "a2-04-07": '''
Tôi cần đổi lịch hẹn ngày mai.|I need to change our meeting plans for tomorrow.|“Need to” là cần; “meeting plans” là kế hoạch cuộc hẹn.
Tôi vừa biết mình phải ở lại trường lâu hơn.|I just found out that I have to stay at school longer.|“Found out” là vừa biết; “have to” là phải.
Tôi xin lỗi vì báo hơi muộn.|I'm sorry for telling you so late.|Sau “sorry for” dùng động từ thêm “-ing”.
Chúng ta có thể chuyển sang chiều thứ Sáu không?|Could we move it to Friday afternoon?|“Could we” hỏi lịch sự; “move it to” là dời sang.
Chiều thứ Sáu tôi có lớp học đàn.|I have a music lesson on Friday afternoon.|“On Friday afternoon” chỉ thời điểm có lịch.
Vậy sáng thứ Bảy có phù hợp không?|Would Saturday morning work instead?|“Would ... work?” hỏi thời gian khác có phù hợp không.
Tôi rảnh sau chín giờ sáng thứ Bảy.|I'm free after nine on Saturday morning.|“After nine” chỉ thời điểm bắt đầu rảnh.
Chúng ta gặp lúc mười giờ nhé?|Shall we meet at ten?|“Shall we” dùng để đề nghị giờ gặp chung.
Mười giờ được, tôi sẽ cập nhật lịch.|Ten works. I'll update my calendar.|“Works” nghĩa là phù hợp; “update” là cập nhật.
Địa điểm hẹn có cần đổi không?|Do we need to change the meeting place too?|“Too” hỏi có đổi thêm địa điểm không.
Không, chúng ta vẫn gặp ở tiệm sách.|No, we'll still meet at the bookshop.|“Still” nhấn mạnh địa điểm không đổi.
Tôi sẽ nhắn cho Lan về giờ mới.|I'll message Lan about the new time.|“Message ... about” là nhắn cho ai về điều gì.
Lan có rảnh sáng thứ Bảy không?|Is Lan free on Saturday morning?|“Is ... free” hỏi thời gian rảnh của Lan.
Tôi sẽ hỏi bạn ấy ngay bây giờ.|I'll ask her right now.|“Right now” là ngay bây giờ; “her” chỉ Lan.
Lan trả lời rằng bạn ấy có thể đến.|Lan replied that she could come.|“Replied that” dẫn nội dung câu trả lời.
Vậy cả ba người đều đi được.|So all three of us can make it.|“Can make it” là có thể đến được; “all three of us” là cả ba.
Cảm ơn bạn đã linh động đổi lịch.|Thank you for being flexible about the change.|“Being flexible” nghĩa là linh động khi đổi kế hoạch.
Lần sau tôi sẽ báo sớm hơn.|Next time, I'll let you know earlier.|“Earlier” so sánh thời điểm thông báo.
Tôi sẽ đặt lời nhắc trên điện thoại.|I'll set a reminder on my phone.|“Set a reminder” là đặt lời nhắc.
Hẹn gặp cả nhóm lúc mười giờ sáng thứ Bảy.|See you all at ten on Saturday morning.|“See you all” là hẹn gặp cả nhóm; “at” chỉ giờ.
''',
    "a2-04-08": '''
Tôi xin lỗi vì đến muộn.|I'm sorry I'm late.|“I'm sorry” dùng để xin lỗi; “late” là muộn.
Xe buýt của tôi đến trễ mười phút.|My bus arrived ten minutes late.|“Arrived ... late” là đến trễ; “ten minutes” chỉ độ trễ.
Tôi đã nhắn tin khi còn ở trạm.|I texted you while I was still at the stop.|“While” chỉ việc đang ở trạm lúc nhắn.
Bạn có nhận được tin nhắn không?|Did you get my message?|“Did you” mở câu hỏi quá khứ; “get” là nhận được.
Có, tôi biết bạn đang trên đường.|Yes, I knew you were on your way.|“On your way” nghĩa là đang trên đường đến.
Tôi đợi trong quán vì ngoài trời nóng.|I waited inside the café because it was hot outside.|“Because” nêu lý do đợi trong quán.
Cảm ơn bạn đã chờ tôi.|Thank you for waiting for me.|Sau “thank you for” dùng động từ thêm “-ing”.
Lần tới tôi sẽ đi chuyến xe sớm hơn.|Next time, I'll take an earlier bus.|“Earlier” là sớm hơn; “next time” là lần sau.
Sáng nay tôi ra khỏi nhà đúng giờ.|I left home on time this morning.|“Left home” là đã rời nhà; “on time” là đúng giờ.
Nhưng trời mưa lớn ngay sau đó.|But it started raining heavily soon after.|“Soon after” là ngay sau đó; “heavily” là mưa lớn.
Tôi phải quay lại lấy ô.|I had to go back for an umbrella.|“Had to” là đã phải; “go back for” là quay lại lấy.
Việc đó làm tôi chậm thêm vài phút.|That made me a few minutes late.|“Made me ... late” diễn tả nguyên nhân khiến chậm.
Tôi xin lỗi vì đã không báo cho bạn sớm hơn.|I'm sorry I didn't tell you sooner.|“Didn't tell” nói việc đã không làm; “sooner” là sớm hơn.
Không sao, chúng ta vẫn còn đủ thời gian.|It's okay. We still have enough time.|“Still” là vẫn; “enough time” là đủ thời gian.
Buổi biểu diễn chưa bắt đầu.|The performance hasn't started yet.|“Hasn't ... yet” nghĩa là đến giờ vẫn chưa bắt đầu.
Chúng ta có thể vào trước khi cửa đóng.|We can go in before the doors close.|“Before” chỉ hạn thời gian; “go in” là vào trong.
Tôi sẽ cất ô rồi đi ngay.|I'll put my umbrella away and come right in.|“Put ... away” là cất đi; “right in” là vào ngay.
Hãy gặp tôi gần hàng ghế thứ ba.|Meet me near the third row of seats.|“Near” chỉ gần; “third row” là hàng thứ ba.
Tôi thấy bạn rồi, tôi đang đi tới.|I can see you. I'm coming over now.|“Am coming over” là đang đi tới chỗ người nghe.
Cảm ơn vì đã hiểu, giờ chúng ta vào nhé.|Thanks for understanding. Let's go in now.|“Let's” đề nghị cùng vào; “now” là bây giờ.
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
