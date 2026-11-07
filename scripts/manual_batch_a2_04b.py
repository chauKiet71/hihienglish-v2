import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-04-03": '''
Cảm ơn bạn đã mời tôi đi xem phim.|Thank you for inviting me to the cinema.|“Thank you for” theo sau bởi động từ thêm “-ing”.
Rất tiếc, tối nay tôi không đi được.|I'm sorry, but I can't make it tonight.|“Can't make it” nghĩa là không thể đến; “tonight” là tối nay.
Tôi phải giúp em trai làm bài tập.|I have to help my younger brother with his homework.|“Have to” nêu việc phải làm; “help ... with” là giúp ai việc gì.
Hy vọng chúng ta có thể đi lần khác.|I hope we can go another time.|“Another time” nghĩa là một dịp khác.
Lời mời ăn tối của bạn thật tốt bụng.|It was kind of you to invite me to dinner.|“It was kind of you to” khen sự tử tế của người mời.
Nhưng tối thứ Sáu tôi đã có hẹn với gia đình.|But I already have family plans on Friday evening.|“Already have plans” nghĩa là đã có lịch; “but” nêu lý do từ chối.
Tôi rất tiếc vì không thể tham gia.|I'm sorry I won't be able to join you.|“Won't be able to” nói không thể tham gia trong tương lai.
Chúc mọi người có một buổi tối vui vẻ.|I hope everyone has a lovely evening.|“Hope ... has” là lời chúc; “everyone” dùng động từ số ít.
Cảm ơn bạn đã nghĩ đến tôi.|Thanks for thinking of me.|“Thinking of me” nghĩa là đã nhớ và mời tôi.
Tôi muốn đi dã ngoại, nhưng Chủ nhật này tôi bận.|I'd love to join the picnic, but I'm busy this Sunday.|“I'd love to” nói mong muốn; “but” nêu trở ngại.
Tôi cần đến thăm ông bà.|I need to visit my grandparents.|“Need to” nói việc cần làm.
Nếu tuần sau bạn lại đi, hãy cho tôi biết nhé.|Please let me know if you go again next week.|“If” nêu điều kiện; “let me know” là cho tôi biết.
Tôi không thể đến buổi họp câu lạc bộ ngày mai.|I can't come to the club meeting tomorrow.|“Can't come to” là không thể tham dự.
Tôi có lịch khám răng vào cùng giờ.|I have a dentist's appointment at the same time.|“At the same time” là trùng giờ; “dentist's appointment” là lịch khám răng.
Bạn có thể gửi cho tôi nội dung buổi họp không?|Could you send me the meeting notes?|“Could you” là cách nhờ lịch sự; “meeting notes” là ghi chú cuộc họp.
Tôi rất cảm kích nếu bạn giúp tôi.|I'd really appreciate your help.|“I'd appreciate” là lời cảm ơn trước một cách lịch sự.
Tôi e rằng thứ Bảy này không phù hợp với tôi.|I'm afraid Saturday doesn't work for me.|“I'm afraid” dùng để từ chối nhẹ nhàng; “doesn't work” là không phù hợp.
Tôi đã hứa giúp mẹ dọn nhà.|I promised to help my mother clean the house.|“Promised to” nghĩa là đã hứa sẽ làm.
Chúng ta thử hẹn vào tuần sau nhé?|Could we meet next week instead?|“Instead” đề xuất thời gian khác; “could we” là cách hỏi lịch sự.
Cảm ơn bạn đã hiểu cho tôi.|Thank you for understanding.|Sau “thank you for” dùng “understanding”.
''',
    "a2-04-04": '''
Bạn có thể gặp tôi lúc hai giờ không?|Can you meet me at two o'clock?|“Can you” hỏi khả năng sắp xếp; “at” chỉ giờ.
Hai giờ tôi vẫn đang học.|I'll still be in class at two.|“Still” nghĩa là vẫn; “will be” nói trạng thái lúc hai giờ.
Ba giờ có được không?|Would three o'clock work instead?|“Would ... work?” hỏi giờ thay thế có phù hợp không.
Được, lúc đó tôi đã học xong.|Yes, my class will be over by then.|“By then” nghĩa là trước hoặc đến giờ đó.
Chúng ta chuyển cuộc hẹn sang chiều thứ Năm nhé?|Could we move our meeting to Thursday afternoon?|“Move ... to” nghĩa là dời sang thời điểm khác.
Chiều thứ Năm tôi phải làm việc.|I have to work on Thursday afternoon.|“Have to” diễn tả việc bắt buộc; “on” đi với ngày.
Thứ Sáu cùng giờ thì sao?|How about the same time on Friday?|“How about” đưa ra phương án mới.
Thứ Sáu phù hợp với tôi hơn.|Friday works better for me.|“Works better for me” là phù hợp hơn với tôi.
Buổi học bắt đầu lúc chín giờ.|The class starts at nine.|Thì hiện tại nói giờ bắt đầu theo lịch.
Tôi đề xuất đến sớm mười lăm phút.|I suggest arriving fifteen minutes early.|Sau “suggest” dùng động từ thêm “-ing”.
Tôi không thể đến trước chín giờ.|I can't get there before nine.|“Can't get there” là không thể đến nơi; “before nine” là trước chín giờ.
Vậy hãy gặp nhau ngay sau buổi học.|Then let's meet right after class.|“Right after” nghĩa là ngay sau; “let's” đề nghị cùng làm.
Bạn có rảnh sáng Chủ nhật không?|Are you free on Sunday morning?|“Are you free” hỏi thời gian rảnh; “on” đi với buổi của ngày.
Tôi có thể gặp sau mười một giờ.|I can meet after eleven.|“After eleven” là sau mười một giờ.
Mười một giờ ba mươi có đủ sớm không?|Is eleven thirty early enough?|“Early enough” hỏi giờ đó có đủ sớm không.
Có, chúng ta vẫn kịp ăn trưa cùng nhau.|Yes, we'll still have time for lunch together.|“Still have time for” là vẫn kịp dành thời gian.
Tôi sẽ sửa giờ trên lịch điện thoại.|I'll change the time in my phone calendar.|“Change the time” là sửa giờ; “in my phone calendar” là trong lịch.
Tôi cũng sẽ báo cho Lan về giờ mới.|I'll tell Lan about the new time too.|“Tell ... about” là báo cho ai về điều gì.
Hãy xác nhận lại trước tối mai.|Please confirm by tomorrow evening.|“By tomorrow evening” là hạn chót xác nhận.
Giờ mới là ba giờ chiều thứ Sáu, đúng không?|The new time is three on Friday afternoon, right?|“Right?” dùng để xác nhận lại thông tin.
''',
    "a2-04-05": '''
Chúng ta nên gặp nhau ở đâu?|Where should we meet?|“Where” hỏi địa điểm; “should” hỏi đề xuất.
Hãy gặp ở cổng phía nam của công viên.|Let's meet at the south gate of the park.|“Let's” đề nghị; “south gate” là cổng phía nam.
Tôi không biết cổng phía nam ở đâu.|I don't know where the south gate is.|Trong câu gián tiếp, “where the south gate is” dùng trật tự câu kể.
Nó ở gần trạm xe buýt số hai.|It's near bus stop number two.|“Near” chỉ gần; “bus stop” là trạm xe buýt.
Vậy tôi sẽ tìm trạm xe đó trước.|Then I'll find that bus stop first.|“Then” nêu bước tiếp theo; “I'll” là sẽ.
Hay chúng ta gặp ngay ở trạm xe?|Or shall we meet at the bus stop itself?|“Shall we” đề nghị; “itself” nhấn mạnh ngay tại trạm.
Được, chỗ đó dễ tìm hơn.|Yes, that's easier to find.|“Easier” là dễ hơn; “to find” là để tìm.
Trạm có mái che nên nếu mưa chúng ta vẫn khô ráo.|The stop has a shelter, so we'll stay dry if it rains.|“So” nêu kết quả; “stay dry” là không bị ướt.
Tôi sẽ đứng cạnh biển tên trạm.|I'll stand by the bus stop sign.|“By” nghĩa là cạnh; “sign” là biển tên.
Bạn mặc áo màu gì để tôi nhận ra?|What color will you wear so I can recognize you?|“So I can” nêu mục đích; “recognize” là nhận ra.
Tôi sẽ mặc áo khoác màu đỏ.|I'll wear a red jacket.|“I'll wear” nói đồ sẽ mặc; “red jacket” là áo khoác đỏ.
Tôi sẽ nhắn khi đến nơi.|I'll text you when I arrive.|“When I arrive” chỉ thời điểm sẽ nhắn.
Nếu không thấy nhau, chúng ta gọi điện nhé.|If we can't find each other, let's call.|“Each other” là lẫn nhau; “if” nêu tình huống.
Lần sau ta thử gặp ở cửa hàng sách.|Next time, let's meet at the bookshop.|“Next time” là lần sau; “at” chỉ điểm gặp.
Cửa hàng sách nằm đối diện quán cà phê.|The bookshop is opposite the café.|“Opposite” nghĩa là đối diện.
Có hai lối vào cửa hàng đó.|That shop has two entrances.|“Entrances” là các lối vào; “two” là hai.
Hãy chọn cửa phía đường lớn.|Let's choose the entrance on the main road.|“On the main road” xác định lối vào phía đường lớn.
Tôi sẽ gửi cho bạn một tấm ảnh cửa hàng.|I'll send you a photo of the shop.|“Send you a photo” là gửi ảnh cho bạn.
Như vậy cả hai sẽ đến cùng một cửa.|That way, we'll both go to the same entrance.|“Both” là cả hai; “the same entrance” là cùng một cửa.
Tôi sẽ đến sớm năm phút để đợi bạn.|I'll arrive five minutes early to wait for you.|“To wait for you” nêu mục đích đến sớm.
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
