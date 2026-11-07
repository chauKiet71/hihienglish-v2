import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-03-12": '''
Số điện thoại trên tờ giấy là 555-0123.|The phone number on the paper is 555-0123.|“The phone number” là chủ ngữ số ít nên đi với “is”; “on the paper” chỉ nơi ghi số.
Ba chữ số đầu là 555.|The first three digits are 555.|“Digits” số nhiều nên dùng “are”; “first” chỉ nhóm đầu.
Bốn chữ số cuối là 0123.|The last four digits are 0123.|“The last four digits” là cụm danh từ số nhiều nên dùng “are”.
Số này có bảy chữ số.|This number has seven digits.|“This number” số ít nên “have” đổi thành “has”.
Số của An kết thúc bằng 23.|An's number ends in 23.|“An's” là sở hữu cách; “ends in” chỉ các chữ số cuối.
Tôi thấy một số điện thoại trên thiệp.|I see a phone number on the card.|“A phone number” là một số chưa xác định; “on the card” chỉ nơi ghi.
Địa chỉ của Mai có số nhà 18.|Mai's address has the house number 18.|“Mai's” là sở hữu cách; “has” đi với “address” số ít.
Ngày trên thiệp là 10 tháng 5.|The date on the card is 10 May.|“The date” số ít đi với “is”; “May” là tên tháng viết hoa.
Buổi gặp diễn ra vào ngày 10 tháng 5.|The meeting is on 10 May.|“On” dùng trước ngày cụ thể; “meeting” là cuộc gặp.
Hôm nay là ngày 9 tháng 5.|Today is 9 May.|Trong cách viết Anh-Anh, ngày đứng trước tháng.
Ngày mai là ngày 10 tháng 5.|Tomorrow is 10 May.|“Tomorrow” chỉ ngày mai; “May” viết hoa.
Ngày sinh trên biểu mẫu là 12 tháng 8.|The date of birth on the form is 12 August.|“Date of birth” nghĩa là ngày sinh; “on the form” chỉ nơi ghi.
Tên tháng này là gì?|What is the name of this month?|“What” hỏi thông tin; “the name” là chủ ngữ số ít nên dùng “is”.
Tháng này là tháng 8.|This month is August.|“This month” số ít đi với “is”; tên tháng viết hoa.
Ngày học đầu tiên là 1 tháng 9.|The first school day is 1 September.|“First” là số thứ tự; “the first school day” số ít dùng “is”.
Trên lịch có một cuộc hẹn vào ngày 3 tháng 11.|There is an appointment on the calendar for 3 November.|“There is” giới thiệu một cuộc hẹn; “for” nêu ngày được đặt hẹn.
Tháng 2 đứng trước tháng 3.|February comes before March.|“Comes before” nói thứ tự các tháng; tên tháng viết hoa.
Ngày 15 là thứ Sáu.|The fifteenth is a Friday.|“The fifteenth” chỉ ngày 15; “a Friday” nói ngày đó rơi vào một thứ Sáu.
Số điện thoại và ngày hẹn đều ở trên thiệp.|The phone number and the date are both on the card.|Hai chủ ngữ nối bằng “and” nên dùng “are”; “both” nghĩa là cả hai.
Xin hãy kiểm tra số và ngày.|Please check the number and the date.|“Please” làm lời yêu cầu lịch sự; “and” nối hai thông tin cần kiểm tra.
''',
    "a1-03-13": '''
Hôm nay là thứ mấy?|What day is it today?|“What day” hỏi thứ trong tuần; “it” là chủ ngữ trong câu hỏi.
Hôm nay là thứ Ba.|It's Tuesday today.|“It's” là “it is”; tên thứ “Tuesday” viết hoa.
Bạn rảnh vào thứ Tư không?|Are you free on Wednesday?|Câu hỏi với “be” đặt “are” trước “you”; “on” dùng với thứ.
Vâng, tôi rảnh vào thứ Tư.|Yes, I'm free on Wednesday.|“I'm” là “I am”; “on” đứng trước ngày trong tuần.
Chúng ta gặp lúc mấy giờ?|What time do we meet?|“What time” hỏi giờ; “do” tạo câu hỏi với chủ ngữ “we”.
Chúng ta gặp lúc bốn giờ.|We meet at four o'clock.|Giới từ “at” dùng trước giờ cụ thể.
Bốn giờ chiều phải không?|Four p.m., right?|“P.m.” chỉ thời gian sau buổi trưa; “right?” hỏi xác nhận.
Đúng, bốn giờ chiều.|Yes, four p.m.|Câu đáp ngắn có thể bỏ động từ khi giờ đã được hỏi rõ.
Bạn có bận vào thứ Năm không?|Are you busy on Thursday?|Câu hỏi với tính từ “busy” dùng “are”; “on” đi với thứ.
Tôi bận vào buổi sáng.|I'm busy in the morning.|“In the morning” chỉ khoảng thời gian buổi sáng.
Bạn rảnh vào buổi chiều không?|Are you free in the afternoon?|“In the afternoon” chỉ khoảng thời gian buổi chiều.
Tôi rảnh sau hai giờ.|I'm free after two o'clock.|“After” chỉ thời gian muộn hơn mốc hai giờ.
Thứ Sáu bạn học lúc nào?|What time is your class on Friday?|“On Friday” nêu ngày; “what time” hỏi giờ của buổi học.
Lớp tôi bắt đầu lúc tám giờ sáng.|My class starts at eight a.m.|“My class” số ít nên “start” thêm “s”; “a.m.” chỉ buổi sáng.
Lớp bạn kết thúc lúc nào?|What time does your class end?|Câu hỏi hiện tại đơn với “your class” số ít dùng “does”.
Lớp kết thúc lúc chín giờ rưỡi.|It ends at half past nine.|“Half past nine” là chín giờ ba mươi; “it” thay cho lớp học.
Chúng ta gặp sau giờ học nhé.|Let's meet after class.|“Let's + động từ nguyên mẫu” là lời đề nghị; “after class” là sau giờ học.
Thứ Bảy lúc mười giờ có phù hợp không?|Does ten o'clock on Saturday work for you?|“Does ... work for you?” hỏi một thời điểm có phù hợp không.
Có, thời gian đó phù hợp.|Yes, that time works for me.|“That time” số ít nên “work” thêm “s”.
Hẹn gặp bạn vào thứ Bảy lúc mười giờ.|See you on Saturday at ten o'clock.|“On” dùng với ngày và “at” dùng với giờ.
''',
    "a1-03-14": '''
Hãy viết giờ bắt đầu.|Write the start time.|Câu mệnh lệnh bắt đầu bằng “Write”; “start time” là giờ bắt đầu.
Giờ bắt đầu là 8:00.|The start time is 8:00.|“The start time” số ít nên dùng “is”; 8:00 là cách ghi giờ.
Hãy viết giờ kết thúc.|Write the end time.|“End time” là giờ kết thúc; “write” là động từ mệnh lệnh.
Giờ kết thúc là 9:30.|The end time is 9:30.|“9:30” là cách viết chín giờ ba mươi trên lịch.
Buổi học kéo dài một giờ rưỡi.|The class lasts an hour and a half.|“Lasts” nói thời lượng với chủ ngữ số ít “the class”.
Trên lịch ghi thứ Hai.|The calendar says Monday.|“The calendar says” nghĩa là lịch ghi; tên thứ viết hoa.
Tôi có lớp vào thứ Hai.|I have class on Monday.|“On” dùng trước ngày trong tuần.
Hãy ghi ngày 5 tháng 6.|Write 5 June.|Câu mệnh lệnh dùng “Write”; cách ghi Anh-Anh đặt ngày trước tháng.
Tôi sẽ ghi ngày vào lịch.|I'll put the date on the calendar.|“I'll” là “I will”; “put ... on the calendar” nghĩa là ghi vào lịch.
Cuộc họp là lúc hai giờ chiều.|The meeting is at two p.m.|“At” đứng trước giờ cụ thể; “p.m.” chỉ sau buổi trưa.
Hãy thêm cuộc họp vào lịch.|Add the meeting to the calendar.|“Add ... to ...” nghĩa là thêm một mục vào lịch.
Giờ đó bị sai.|That time is wrong.|“That time” là chủ ngữ số ít nên đi với “is”; “wrong” là sai.
Hãy đổi hai giờ thành ba giờ.|Change two o'clock to three o'clock.|“Change ... to ...” diễn tả đổi từ giờ cũ sang giờ mới.
Bây giờ lịch ghi ba giờ.|Now the calendar says three o'clock.|“Now” nêu kết quả sau khi sửa; “says” đi với “the calendar”.
Tôi có cuộc hẹn vào thứ Tư.|I have an appointment on Wednesday.|“An” dùng trước “appointment”; “on” dùng với thứ trong tuần.
Cuộc hẹn bắt đầu lúc mười giờ.|The appointment starts at ten o'clock.|“Starts” đi với “appointment” số ít; “at” nêu giờ.
Hãy kiểm tra ngày và giờ.|Check the date and time.|Câu mệnh lệnh bắt đầu bằng “Check”; “and” nối hai thông tin.
Ngày đã đúng nhưng giờ còn sai.|The date is right, but the time is wrong.|“But” nối hai ý đối lập; “right” và “wrong” là tính từ.
Tôi đã sửa giờ trên lịch.|I changed the time on the calendar.|“Changed” là quá khứ của “change”; “on the calendar” nêu nơi sửa.
Bây giờ mọi thông tin đều đúng.|All the details are correct now.|“Details” số nhiều nên đi với “are”; “now” chỉ kết quả hiện tại.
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
