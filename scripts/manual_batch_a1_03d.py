import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-03-09": '''
Sinh nhật bạn là khi nào?|When is your birthday?|“When” hỏi thời gian; “your birthday” là chủ ngữ số ít nên dùng “is”.
Sinh nhật tôi là ngày 8 tháng 1.|My birthday is on 8 January.|Dùng “on” trước ngày cụ thể; tên tháng “January” viết hoa.
Tôi sinh vào tháng 4.|I was born in April.|“Was born” diễn tả sự ra đời; “in” dùng trước tháng.
Tôi sinh ngày 12 tháng 4.|I was born on 12 April.|“On” dùng với ngày tháng cụ thể; “was born” chỉ sự kiện trong quá khứ.
Hôm nay là sinh nhật tôi.|Today is my birthday.|“Today” là chủ ngữ chỉ hôm nay; “my” cho biết sinh nhật của tôi.
Ngày mai là sinh nhật em trai tôi.|Tomorrow is my younger brother's birthday.|Dấu sở hữu “'s” sau “brother” diễn tả sinh nhật của em trai.
Sinh nhật mẹ tôi vào tháng 7.|My mother's birthday is in July.|Dùng “in” với tháng; “mother's” là sở hữu cách.
Sinh nhật bố tôi vào ngày 20 tháng 9.|My father's birthday is on 20 September.|Dùng “on” vì có ngày cụ thể; “father's” nghĩa là của bố.
Tôi tròn mười tuổi vào thứ Hai.|I turn ten on Monday.|“Turn ten” nghĩa là bước sang tuổi mười; “on” dùng trước thứ trong tuần.
Cô ấy tròn mười tám tuổi hôm nay.|She turns eighteen today.|Chủ ngữ “she” làm “turn” thêm “s”; “today” chỉ thời điểm.
Bạn tròn bao nhiêu tuổi vào sinh nhật này?|How old will you be on your birthday?|“Will ... be” hỏi tuổi sẽ đạt tới; “on” dùng với ngày sinh nhật.
Tôi sẽ tròn mười lăm tuổi.|I will be fifteen.|“Will be + số tuổi” nói tuổi trong tương lai; không cần “years old”.
Tháng sinh của bạn là tháng nào?|What month is your birthday in?|“What month” hỏi tháng; “in” đi với tháng và có thể đặt cuối câu hỏi.
Sinh nhật tôi vào tháng 11.|My birthday is in November.|“In” dùng trước tháng khi không nêu ngày cụ thể.
Sinh nhật tôi còn ba ngày nữa.|My birthday is in three days.|“In three days” nghĩa là sau ba ngày nữa.
Sinh nhật của bạn đã qua chưa?|Has your birthday passed yet?|“Has ... passed” hỏi sự kiện đã qua hay chưa; “yet” dùng trong câu hỏi.
Chưa, sinh nhật tôi vào tuần tới.|No, my birthday is next week.|“Next week” tự chỉ thời gian, không cần giới từ “in”.
Tôi nhớ ngày sinh của bạn.|I remember your birthday.|“Remember” là động từ nhớ; “your birthday” là điều được nhớ.
Tôi đã ghi ngày sinh của bạn vào lịch.|I put your birthday on my calendar.|“Put ... on my calendar” nghĩa là ghi một sự kiện vào lịch.
Chúc mừng sinh nhật!|Happy birthday!|“Happy birthday” là lời chúc cố định dùng vào ngày sinh nhật.
''',
    "a1-03-10": '''
Bạn rảnh lúc nào?|When are you free?|“When” hỏi thời gian; câu hỏi với “be” đảo “are” trước “you”.
Tôi rảnh vào thứ Sáu.|I'm free on Friday.|“On” dùng trước thứ trong tuần; “I'm” là “I am”.
Chúng ta gặp nhau lúc mấy giờ?|What time shall we meet?|“Shall we” là cách đề nghị cùng quyết định giờ gặp.
Chúng ta gặp lúc ba giờ nhé.|Let's meet at three o'clock.|“Let's + động từ nguyên mẫu” là lời đề nghị; “at” đứng trước giờ.
Ba giờ có được không?|Is three o'clock okay?|“Three o'clock” là chủ ngữ chỉ thời điểm; “okay” hỏi có phù hợp không.
Tôi bận lúc ba giờ.|I'm busy at three o'clock.|“At” dùng trước giờ cụ thể; “busy” là tính từ sau “am”.
Bốn giờ thì sao?|How about four o'clock?|“How about” dùng để đề xuất một lựa chọn khác.
Bốn giờ phù hợp với tôi.|Four o'clock works for me.|“Works for me” nghĩa là thời gian đó phù hợp với tôi.
Chúng ta gặp vào thứ Bảy nhé.|Let's meet on Saturday.|“On” dùng trước ngày trong tuần; “let's” đưa ra lời hẹn.
Tôi không rảnh vào thứ Bảy.|I'm not free on Saturday.|“Not” đặt sau “am” để phủ định; “on” đi với thứ.
Chủ nhật bạn có rảnh không?|Are you free on Sunday?|Câu hỏi với “be” đặt “are” trước “you”.
Tôi rảnh vào buổi sáng.|I'm free in the morning.|“In the morning” chỉ khoảng thời gian buổi sáng.
Chúng ta gặp lúc mười giờ sáng nhé.|Let's meet at ten a.m.|“At” dùng trước giờ; “a.m.” chỉ buổi sáng.
Địa điểm gặp là ở đâu?|Where shall we meet?|“Where” hỏi địa điểm; “shall we” dùng khi cùng sắp xếp kế hoạch.
Chúng ta gặp trước thư viện.|Let's meet in front of the library.|“In front of” chỉ vị trí phía trước; “the library” là thư viện đã biết.
Cuộc hẹn của chúng ta là Chủ nhật lúc mười giờ.|Our meeting is on Sunday at ten o'clock.|“On” dùng với ngày và “at” dùng với giờ cụ thể.
Tôi sẽ đến sớm năm phút.|I'll arrive five minutes early.|“I'll” là “I will”; “five minutes early” là sớm năm phút.
Nếu muộn, tôi sẽ nhắn tin.|If I'm late, I'll text you.|“If” đưa ra điều kiện; “I'll” nói việc sẽ làm nếu đến muộn.
Bạn có thể xác nhận giờ hẹn không?|Can you confirm the time?|Sau “can” dùng động từ nguyên mẫu “confirm”.
Vâng, hẹn gặp bạn lúc mười giờ.|Yes, see you at ten o'clock.|“See you” là lời chào khi đã hẹn; “at” nêu giờ gặp.
''',
    "a1-03-11": '''
Tôi nghe thấy số không.|I hear zero.|“Hear” nói về số được nghe; “zero” nghĩa là số không.
Tôi nghe thấy số một.|I hear one.|“One” là số một; hiện tại đơn với “I” dùng “hear”.
Số tiếp theo là hai.|The next number is two.|“The next number” là chủ ngữ số ít nên đi với “is”.
Bạn nói số ba hay số bốn?|Did you say three or four?|“Did” hỏi lại điều vừa nghe; “or” đưa ra hai lựa chọn.
Tôi nói số bốn.|I said four.|“Said” là quá khứ của “say”, nhắc lại số vừa nói.
Tôi nghe thấy năm và sáu.|I hear five and six.|“And” nối hai số cùng được nghe thấy.
Số bảy đứng trước số tám.|Seven comes before eight.|“Comes before” diễn tả thứ tự; “seven” là chủ ngữ số ít.
Số chín đứng sau số tám.|Nine comes after eight.|“Comes after” nói số chín theo sau số tám.
Xin hãy đọc số mười.|Please say the number ten.|“Please” làm câu yêu cầu lịch sự; “the number ten” xác định số cần đọc.
Tôi nghe thấy số mười một.|I hear eleven.|“Eleven” là số 11; “hear” dùng để nói điều nghe được.
Đó là mười hai, không phải hai mươi.|That's twelve, not twenty.|“That's” là “that is”; “not twenty” sửa số bị nghe nhầm.
Tôi nghe thấy số mười ba.|I hear thirteen.|“Thirteen” là 13, có đuôi “-teen” trong cách viết.
Tôi nghe thấy số ba mươi.|I hear thirty.|“Thirty” là 30, có đuôi “-ty” trong cách viết.
Số đó là mười bốn hay bốn mươi?|Is that fourteen or forty?|Câu hỏi với “be” bắt đầu bằng “is”; “or” nêu hai số dễ nhầm.
Xin hãy nhấn rõ âm cuối của “fifteen”.|Please stress the end of “fifteen”.|“Stress” là nhấn âm; “fifteen” thường nhấn vào âm tiết cuối khi nói riêng.
Tôi nghe thấy số năm mươi.|I hear fifty.|“Fifty” là 50; câu ngắn tập trung vào nhận diện số nghe được.
Số tiếp theo là sáu mươi.|The next number is sixty.|“Next” chỉ số tiếp theo; “the next number” số ít dùng “is”.
Tôi đã nghe bảy mươi, không phải mười bảy.|I heard seventy, not seventeen.|“Heard” là quá khứ của “hear”; “not seventeen” sửa sự nhầm lẫn.
Số cuối cùng là chín mươi chín.|The last number is ninety-nine.|Số ghép “ninety-nine” dùng dấu gạch nối.
Hãy đọc lại số một trăm.|Please say one hundred again.|“Again” yêu cầu lặp lại; “one hundred” không thêm “s” vào “hundred”.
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
