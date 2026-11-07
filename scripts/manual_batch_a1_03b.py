import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-03-03": '''
Số điện thoại của bạn là gì?|What is your phone number?|“Your phone number” là chủ ngữ số ít nên câu hỏi dùng “is”.
Số của tôi là 555-0101.|My number is 555-0101.|“My number” là chủ ngữ số ít nên dùng “is”; các chữ số là ví dụ.
Bạn có thể nói lại số đó không?|Can you say that number again?|Sau “can” dùng động từ nguyên mẫu “say”; “again” yêu cầu lặp lại.
Xin hãy nói từng chữ số.|Please say each digit.|“Each digit” nghĩa là từng chữ số; “please” làm lời yêu cầu lịch sự.
Chữ số đầu tiên là năm.|The first digit is five.|“First” là số thứ tự; “the first digit” là chủ ngữ số ít.
Chữ số thứ hai cũng là năm.|The second digit is also five.|“Also” đứng sau “is” để nói chữ số thứ hai cũng giống như vậy.
Ba chữ số đầu là năm, năm, năm.|The first three digits are five, five, five.|“Digits” số nhiều nên đi với “are”; dấu phẩy ngăn các số khi đọc.
Chữ số tiếp theo là số không.|The next digit is zero.|“Zero” là số không; “the next digit” số ít nên dùng “is”.
Tôi nghe thấy số một hay số bảy?|Did I hear one or seven?|“Did” hỏi lại điều vừa nghe; “or” đưa ra hai khả năng.
Tôi nói số một.|I said one.|“Said” là quá khứ của “say”, nhắc lại chữ số đã nói.
Số đó có mười chữ số.|That number has ten digits.|“That number” số ít nên dùng “has”; “digits” số nhiều sau “ten”.
Tôi đã bỏ sót một chữ số.|I missed one digit.|“Missed” là quá khứ của “miss”, nói một chữ số không được ghi lại.
Xin hãy đọc nhóm số cuối.|Please read the last group of digits.|“The last group” chỉ nhóm cuối xác định; “of digits” nêu nhóm gồm các chữ số.
Nhóm số cuối là không, một, không, hai.|The last digits are zero, one, zero, two.|“Digits” số nhiều nên dùng “are”; đọc từng chữ số riêng.
Tôi sẽ đọc lại số điện thoại của bạn.|I'll read your phone number back.|“Read back” nghĩa là đọc lại thông tin để xác nhận; “I'll” là “I will”.
Vâng, số đó đúng.|Yes, that number is correct.|“That number” chỉ số vừa được đọc; “correct” là tính từ sau “is”.
Không, chữ số cuối là ba.|No, the last digit is three.|“No” bác bỏ số trước đó; “the last digit” là chủ ngữ số ít.
Tôi có thể lưu số của bạn không?|Can I save your number?|“Can I” xin phép; sau “can” dùng động từ nguyên mẫu “save”.
Bạn có thể nhắn tin cho tôi theo số này.|You can text me at this number.|“Text” là động từ nghĩa là nhắn tin; “at this number” chỉ số liên lạc.
Cảm ơn, tôi đã ghi lại số.|Thanks, I wrote the number down.|“Wrote down” là quá khứ của “write down”, nghĩa là ghi lại.
''',
    "a1-03-04": '''
Hôm nay là ngày mấy?|What is today's date?|“Today's” là dạng sở hữu, nghĩa là của hôm nay; “date” là ngày tháng.
Hôm nay là ngày 3 tháng 11.|Today is 3 November.|Trong cách ghi Anh-Anh, ngày đứng trước tháng; “today” là chủ ngữ đi với “is”.
Ngày mai là ngày 4 tháng 11.|Tomorrow is 4 November.|“Tomorrow” chỉ ngày mai; tên tháng “November” viết hoa.
Hôm qua là ngày 2 tháng 11.|Yesterday was 2 November.|“Yesterday” chỉ hôm qua nên dùng động từ quá khứ “was”.
Tháng này là tháng 11.|This month is November.|“This month” là chủ ngữ số ít nên dùng “is”; tên tháng viết hoa.
Sinh nhật bạn là ngày nào?|When is your birthday?|“When” hỏi thời gian; “your birthday” là chủ ngữ số ít.
Sinh nhật tôi là ngày 15 tháng 5.|My birthday is on 15 May.|Giới từ “on” dùng trước ngày cụ thể; “May” viết hoa.
Sinh nhật mẹ tôi là ngày 1 tháng 6.|My mother's birthday is on 1 June.|“Mother's” là sở hữu cách; “on” đứng trước ngày cụ thể.
Lớp học bắt đầu vào ngày 10 tháng 9.|The class starts on 10 September.|“On” dùng với ngày tháng cụ thể; “class” số ít nên “start” thêm “s”.
Cuộc họp diễn ra vào ngày 20 tháng 3.|The meeting is on 20 March.|“Is on” nêu ngày diễn ra; tên tháng “March” viết hoa.
Hôm nay là ngày đầu tiên của tháng.|Today is the first day of the month.|“First” là số thứ tự; “the” dùng trước vị trí đầu tiên xác định.
Ngày mai là ngày cuối cùng của tháng.|Tomorrow is the last day of the month.|“The last day” chỉ ngày cuối cùng xác định của tháng.
Tháng 1 là tháng đầu tiên của năm.|January is the first month of the year.|“January” viết hoa; “first” là số thứ tự.
Tháng 12 là tháng cuối cùng của năm.|December is the last month of the year.|“Last month” chỉ tháng cuối; “December” là tên riêng viết hoa.
Một năm có mười hai tháng.|A year has twelve months.|“A year” số ít nên dùng “has”; “months” số nhiều sau “twelve”.
Tháng 2 đến sau tháng 1.|February comes after January.|“Comes after” nói thứ tự; tên các tháng đều viết hoa.
Tháng 7 đến trước tháng 8.|July comes before August.|“Comes before” diễn tả tháng đứng trước.
Ngày trên thiệp là ngày 12 tháng 4.|The date on the card is 12 April.|“On the card” chỉ nơi ghi ngày; “the date” số ít dùng “is”.
Xin hãy viết ngày hôm nay.|Please write today's date.|“Please” làm câu yêu cầu lịch sự; “today's date” là ngày hôm nay.
Bạn có thể đọc ngày này không?|Can you read this date?|Sau “can” dùng động từ nguyên mẫu “read”; “this date” chỉ ngày đang xem.
''',
    "a1-03-05": '''
Hôm nay là thứ Hai.|Today is Monday.|Tên ngày trong tuần “Monday” luôn viết hoa.
Ngày mai là thứ Ba.|Tomorrow is Tuesday.|“Tomorrow” chỉ ngày mai; tên thứ “Tuesday” viết hoa.
Hôm qua là Chủ nhật.|Yesterday was Sunday.|“Yesterday” nói quá khứ nên dùng “was”.
Bạn học vào thứ Tư à?|Do you study on Wednesday?|Câu hỏi hiện tại đơn với “you” dùng “do”; “on” dùng trước ngày trong tuần.
Tôi học tiếng Anh vào thứ Tư.|I study English on Wednesday.|“On” dùng với thứ trong tuần; “English” viết hoa vì là tên ngôn ngữ.
Tôi chơi bóng đá vào thứ Năm.|I play football on Thursday.|“On Thursday” nêu ngày diễn ra hoạt động.
Chúng tôi gặp nhau vào thứ Sáu.|We meet on Friday.|Hiện tại đơn diễn tả lịch thường lệ; “on” đứng trước “Friday”.
Tôi nghỉ vào thứ Bảy.|I rest on Saturday.|“Rest” là động từ nói hoạt động nghỉ ngơi; thứ trong tuần viết hoa.
Tôi thăm bà vào Chủ nhật.|I visit my grandmother on Sunday.|“Visit” ở hiện tại đơn với “I” không thêm “s”; “on Sunday” chỉ ngày.
Một tuần có bảy ngày.|A week has seven days.|“A week” số ít nên dùng “has”; “days” số nhiều.
Thứ Hai là ngày đầu tiên của tuần học.|Monday is the first day of the school week.|“First” là số thứ tự; “Monday” viết hoa.
Thứ Sáu là ngày cuối của tuần học.|Friday is the last day of the school week.|“The last day” nêu vị trí cuối của tuần học.
Thứ Bảy và Chủ nhật là những ngày cuối tuần.|Saturday and Sunday are weekend days.|Hai ngày nối bằng “and” tạo chủ ngữ số nhiều, nên dùng “are”; “days” cũng ở dạng số nhiều.
Hôm nay là thứ mấy?|What day is it today?|“What day” hỏi thứ trong tuần; “it” là chủ ngữ giả trong câu hỏi.
Hôm nay là thứ Năm.|It's Thursday today.|“It's” là “it is”; tên thứ “Thursday” viết hoa.
Ngày học tiếp theo là thứ Hai.|The next school day is Monday.|“The next school day” số ít nên dùng “is”.
Bạn rảnh vào thứ Bảy không?|Are you free on Saturday?|Câu hỏi với “be” đảo “are” lên trước “you”; “on” dùng với thứ.
Không, tôi bận vào thứ Bảy.|No, I'm busy on Saturday.|“Busy” là tính từ sau “am”; “No” trả lời phủ định.
Vậy chúng ta gặp nhau vào Chủ nhật nhé.|Then let's meet on Sunday.|“Let's + động từ nguyên mẫu” là lời đề nghị; “then” nối với tình huống trước.
Tôi sẽ ghi thứ đó vào lịch.|I'll put that day on my calendar.|“I'll” là “I will”; “put ... on my calendar” nghĩa là ghi vào lịch.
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
