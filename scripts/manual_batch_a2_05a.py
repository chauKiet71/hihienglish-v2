import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-04-15": '''
Tôi muốn mời cả nhóm đến bữa tiệc sinh nhật.|I want to invite the whole group to my birthday party.|“Invite ... to” là mời đến; “whole group” là cả nhóm.
Tôi viết một tin nhắn ngắn cho mọi người.|I write a short message to everyone.|“A short message” là tin nhắn ngắn; “to everyone” chỉ người nhận.
Tôi ghi rõ bữa tiệc diễn ra vào thứ Bảy.|I say clearly that the party is on Saturday.|“Say clearly” là nói rõ; “on” đi với ngày.
Giờ bắt đầu là sáu giờ tối.|It starts at six in the evening.|“Starts” nói giờ bắt đầu; “in the evening” chỉ buổi tối.
Địa điểm là nhà tôi trên đường Hoa Mai.|It's at my house on Hoa Mai Street.|“At my house” chỉ nơi; “on” đi với tên đường.
Tôi thêm câu: “Bạn có muốn đến không?”|I add, “Would you like to come?”|“Would you like to” tạo lời mời lịch sự.
Tôi nhờ mọi người trả lời trước thứ Năm.|I ask everyone to reply by Thursday.|“Ask ... to reply” là nhờ trả lời; “by Thursday” là hạn chót.
Ba người bạn đã nhận lời ngay.|Three friends said yes right away.|“Said yes” là nhận lời; “right away” là ngay.
Một bạn nói chưa chắc mình có thể đến.|One friend said she wasn't sure she could come.|“Wasn't sure” là chưa chắc; “could come” là có thể đến.
Tôi bảo bạn ấy có thể báo lại vào ngày mai.|I told her she could let me know tomorrow.|“Let me know” là cho tôi biết; “tomorrow” là ngày mai.
Sáng thứ Sáu, tôi kiểm tra lại danh sách khách.|On Friday morning, I check the guest list again.|“Guest list” là danh sách khách; “again” là lại.
Tôi thấy một bạn chưa nhận được địa chỉ.|I see that one friend hasn't received the address.|“Hasn't received” là vẫn chưa nhận được tính đến lúc này.
Tôi gửi riêng cho bạn ấy vị trí nhà tôi.|I send her my home's location in a separate message.|“Separate message” là tin nhắn riêng; “location” là vị trí.
Bạn ấy hỏi cổng nhà tôi màu gì.|She asks what color my gate is.|Trong câu gián tiếp, “what color my gate is” dùng trật tự câu kể.
Tôi nói cổng màu xanh và có cây lớn bên cạnh.|I say the gate is blue and has a large tree beside it.|“Beside it” là bên cạnh cổng; “has” đi với “gate”.
Tôi cũng nhắc lại giờ bắt đầu cho cả nhóm.|I also remind the group of the start time.|“Remind ... of” là nhắc ai về một thông tin.
Tôi viết: “Hẹn gặp mọi người lúc sáu giờ tối thứ Bảy.”|I write, “See you all at six on Saturday evening.”|“See you all” là hẹn cả nhóm; “at” chỉ giờ.
Một bạn hỏi có cần mang đồ ăn không.|A friend asks if she needs to bring food.|“Asks if” dẫn câu hỏi có hoặc không.
Tôi đáp rằng tôi đã chuẩn bị đủ đồ ăn.|I reply that I've prepared enough food.|“Enough food” là đủ thức ăn; “reply that” dẫn lời đáp.
Giờ mọi người đều biết thời gian và địa điểm.|Now everyone knows the time and place.|“Everyone” là mọi người nhưng dùng động từ số ít “knows”.
''',
    "a2-05-01": '''
Kỳ nghỉ vừa rồi bạn đã đi đâu?|Where did you go on your last holiday?|“Where did you go” hỏi điểm đến trong quá khứ.
Tôi đã đến Đà Lạt cùng gia đình.|I went to Da Lat with my family.|“Went” là quá khứ của “go”; “to” chỉ nơi đến.
Đà Lạt nằm trên cao nguyên.|Da Lat is in the highlands.|“Is” nói vị trí hiện tại; “in the highlands” là trên vùng cao.
Chúng tôi ở đó ba ngày.|We stayed there for three days.|“For three days” chỉ thời gian ở lại.
Thời tiết mát hơn ở quê tôi.|The weather was cooler than in my hometown.|“Cooler than” so sánh thời tiết hai nơi.
Tôi thích những con đường có nhiều cây.|I liked the tree-lined streets.|“Tree-lined” mô tả đường có nhiều cây.
Ngày đầu tiên, chúng tôi đi quanh hồ.|On the first day, we walked around the lake.|“On the first day” chỉ ngày đầu; “around” là quanh.
Tôi chụp ảnh những bông hoa gần bờ hồ.|I took photos of flowers near the lakeside.|“Took photos of” là chụp ảnh; “near” là gần.
Buổi chiều, chúng tôi thăm một khu vườn.|In the afternoon, we visited a garden.|“Visited” là đã thăm; “in the afternoon” chỉ buổi chiều.
Khu vườn có nhiều loại hoa khác nhau.|The garden had many different kinds of flowers.|“Had” là đã có; “different kinds of” là nhiều loại.
Ngày thứ hai, tôi đến một khu chợ.|On the second day, I went to a market.|“Second day” là ngày thứ hai; “went to” là đã đến.
Tôi mua dâu tây cho ông bà.|I bought strawberries for my grandparents.|“Bought” là quá khứ của “buy”; “for” chỉ người nhận.
Mẹ tôi chọn một ít trà địa phương.|My mother chose some local tea.|“Chose” là quá khứ của “choose”; “local” là địa phương.
Chúng tôi ăn tối tại một quán nhỏ.|We had dinner at a small restaurant.|“Had dinner” là đã ăn tối; “at” chỉ quán.
Tôi thử một món súp nóng.|I tried a bowl of hot soup.|“Tried” là đã thử; “a bowl of” chỉ một bát.
Ngày cuối, chúng tôi đi dạo trước khi về.|On the last day, we took a walk before leaving.|“On the last day” là ngày cuối; “before leaving” chỉ thứ tự.
Tôi muốn ở lại lâu hơn một chút.|I wanted to stay a little longer.|“Wanted to” nói mong muốn khi ấy; “a little longer” là lâu hơn một chút.
Tôi gửi bưu thiếp cho bạn thân.|I sent a postcard to my best friend.|“Sent ... to” là gửi cho; “postcard” là bưu thiếp.
Đà Lạt là điểm đến tôi nhớ nhất trong kỳ nghỉ.|Da Lat was the most memorable place on my holiday.|“Most memorable” là đáng nhớ nhất; “on my holiday” chỉ kỳ nghỉ.
Tôi hy vọng có thể quay lại vào năm sau.|I hope I can go back next year.|“Hope” diễn tả mong muốn; “go back” là quay lại.
''',
    "a2-05-02": '''
Bạn đã đi đến Huế bằng phương tiện gì?|How did you travel to Hue?|“How did you travel” hỏi cách di chuyển trong quá khứ.
Tôi đi tàu hỏa cùng bố mẹ.|I went by train with my parents.|“By train” chỉ phương tiện; “went” là đã đi.
Chuyến tàu khởi hành lúc bảy giờ tối.|The train left at seven in the evening.|“Left” là đã khởi hành; “at seven” chỉ giờ.
Chúng tôi đến ga sớm nửa tiếng.|We arrived at the station half an hour early.|“Arrived at” dùng với địa điểm; “early” là sớm.
Tôi mang theo một chiếc túi nhỏ.|I carried a small bag with me.|“Carried ... with me” là mang theo bên mình.
Bố tôi kiểm tra số toa trên vé.|My father checked the carriage number on the tickets.|“Checked” là đã kiểm tra; “carriage number” là số toa.
Chúng tôi tìm ghế gần cửa sổ.|We found seats near the window.|“Found” là đã tìm thấy; “near the window” là gần cửa sổ.
Tôi nhìn những ngôi nhà khi tàu rời thành phố.|I watched the houses as the train left the city.|“As” chỉ hai việc xảy ra cùng lúc.
Tôi ngủ một lúc trên đường đi.|I slept for a while during the journey.|“For a while” là một lúc; “during the journey” là trong chuyến đi.
Sáng hôm sau chúng tôi đến Huế.|The next morning, we arrived in Hue.|“Arrived in” dùng với thành phố; “the next morning” là sáng hôm sau.
Từ ga, chúng tôi đi taxi đến khách sạn.|From the station, we took a taxi to the hotel.|“Took a taxi” là đã đi taxi; “from ... to” chỉ lộ trình.
Chuyến taxi mất khoảng mười lăm phút.|The taxi ride took about fifteen minutes.|“Took” nói thời gian chuyến đi cần.
Chúng tôi chọn taxi vì có nhiều hành lý.|We chose a taxi because we had a lot of luggage.|“Because” nêu lý do; “luggage” là hành lý.
Ngày hôm sau, chúng tôi thuê xe đạp.|The following day, we rented bicycles.|“Rented” nghĩa là đã thuê; “the following day” là ngày kế tiếp.
Đạp xe giúp tôi ngắm thành phố chậm rãi.|Cycling let me see the city at a slower pace.|“Let me see” là cho phép tôi ngắm; “slower pace” là nhịp chậm hơn.
Chúng tôi dừng lại ở một quán ven đường.|We stopped at a roadside café.|“Stopped at” là đã dừng ở; “roadside” là ven đường.
Trời nóng nên tôi uống nước lạnh.|It was hot, so I had a cold drink.|“So” nêu kết quả; “had a cold drink” là đã uống nước lạnh.
Khi về nhà, chúng tôi lại đi tàu.|We took the train again on the way home.|“Again” là lần nữa; “on the way home” là trên đường về.
Tôi thích tàu vì có thể ngắm cảnh.|I like trains because I can enjoy the view.|“Because” nêu lý do; “enjoy the view” là ngắm cảnh.
Lần tới tôi muốn thử đi máy bay.|Next time, I'd like to try flying.|“I'd like to” là muốn; “try flying” là thử đi máy bay.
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
