import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-02-06": '''
Trước đây tôi thường ngủ muộn.|I used to go to bed late.|“Used to” nói thói quen trong quá khứ nay đã đổi.
Bây giờ tôi cố gắng ngủ trước mười giờ.|Now I try to go to bed before ten.|“Try to” diễn tả cố gắng; “before ten” chỉ thời điểm.
Tôi đặt báo thức sớm hơn mười lăm phút.|I set my alarm fifteen minutes earlier.|“Earlier” so sánh thời điểm; “fifteen minutes” là mười lăm phút.
Buổi sáng tôi có thêm thời gian ăn sáng.|I have more time for breakfast in the morning.|“More time for” nghĩa là có thêm thời gian cho việc gì.
Trước đây tôi bỏ bữa sáng khá thường xuyên.|I often skipped breakfast before.|“Skipped breakfast” là đã bỏ bữa sáng; “before” là trước đây.
Giờ tôi luôn ăn một chút trước khi ra ngoài.|Now I always eat something before going out.|“Always” nghĩa là luôn; “before going out” chỉ thứ tự.
Tôi cũng thay đổi cách đến trường.|I also changed how I get to school.|“Changed” là đã thay đổi; “how” chỉ cách đi.
Tôi từng đi xe buýt mỗi ngày.|I used to take the bus every day.|“Used to” nói thói quen cũ; “take the bus” là đi xe buýt.
Hiện nay tôi đi bộ nếu thời tiết đẹp.|These days, I walk if the weather is nice.|“These days” nghĩa là hiện nay; “if” nêu điều kiện.
Đi bộ giúp tôi vận động nhiều hơn.|Walking helps me get more exercise.|Cụm “Walking” làm chủ ngữ; “more exercise” là vận động nhiều hơn.
Tôi không thay đổi tất cả mọi thứ cùng lúc.|I didn't change everything at once.|“At once” ở đây là cùng lúc; “didn't” phủ định quá khứ.
Tôi bắt đầu bằng một việc nhỏ mỗi tuần.|I started with one small change each week.|“Started with” nghĩa là bắt đầu bằng; “each week” là mỗi tuần.
Tuần đầu tiên, tôi uống thêm nước.|In the first week, I drank more water.|“Drank” là quá khứ của “drink”; “more” là nhiều hơn.
Tuần tiếp theo, tôi bớt dùng điện thoại trước khi ngủ.|The next week, I used my phone less before bed.|“Less” nghĩa là ít hơn; “before bed” là trước khi ngủ.
Lúc đầu việc đó hơi khó.|It was a little difficult at first.|“At first” nghĩa là lúc đầu; “a little” là hơi.
Sau vài tuần, tôi đã quen với lịch mới.|After a few weeks, I got used to the new routine.|“Got used to” nghĩa là đã quen với điều gì.
Bây giờ tôi thấy tỉnh táo hơn trong lớp.|Now I feel more alert in class.|“More alert” là tỉnh táo hơn; “in class” là trong giờ học.
Bạn có muốn thay đổi thói quen nào không?|Is there a habit you want to change?|“There is” dùng để hỏi có thói quen nào; “want to change” là muốn đổi.
Tôi muốn đọc sách thường xuyên hơn.|I want to read more often.|“More often” so sánh tần suất đọc.
Tôi sẽ đọc mười phút mỗi tối để bắt đầu.|I'll start by reading for ten minutes every evening.|“Start by reading” là bắt đầu bằng việc đọc; “for” chỉ thời lượng.
''',
    "a2-02-07": '''
Chiều thứ Bảy này bạn có rảnh không?|Are you free this Saturday afternoon?|“Are you free” hỏi có rảnh; “this Saturday afternoon” chỉ thời điểm.
Tôi rảnh sau hai giờ.|I'm free after two o'clock.|“After two o'clock” nghĩa là sau hai giờ.
Bạn có muốn đi đạp xe với tôi không?|Would you like to go cycling with me?|“Would you like to” dùng để rủ một cách lịch sự.
Nghe hay đấy, chúng ta sẽ đi đâu?|That sounds good. Where shall we go?|“Where shall we go?” hỏi nơi sẽ đi cùng nhau.
Chúng ta có thể đạp xe quanh hồ.|We could cycle around the lake.|“Could” gợi ý một khả năng; “around” là quanh.
Đường quanh hồ có dài không?|Is the path around the lake long?|“Is ... long” hỏi độ dài; “path” là đường đi.
Không, chỉ khoảng ba cây số.|No, it's only about three kilometers.|“Only about” nghĩa là chỉ khoảng.
Bạn có cần mượn xe đạp không?|Do you need to borrow a bike?|“Need to” là cần; “borrow” là mượn.
Không, tôi có xe đạp ở nhà.|No, I have a bike at home.|“At home” chỉ nơi có xe.
Chúng ta gặp nhau ở cổng công viên nhé?|Shall we meet at the park gate?|“Shall we” dùng để đề nghị cùng làm; “at” chỉ điểm gặp.
Được, ba giờ có ổn không?|Sure. Is three o'clock okay?|“Is ... okay?” hỏi giờ đề xuất có phù hợp không.
Ba giờ rất hợp với tôi.|Three o'clock works well for me.|“Works well for me” nghĩa là phù hợp với tôi.
Chúng ta có thể rủ Lan cùng đi.|We could invite Lan to join us.|“Invite ... to join us” là rủ ai tham gia.
Lan cũng thích đạp xe phải không?|Lan likes cycling too, doesn't she?|Đuôi hỏi “doesn't she?” dùng để xác nhận ý vừa nói.
Đúng rồi, tôi sẽ nhắn tin cho bạn ấy.|Yes, I'll send her a message.|“I'll” diễn tả quyết định sẽ làm; “her” chỉ Lan.
Nếu trời mưa thì chúng ta làm gì?|What shall we do if it rains?|“If” nêu điều kiện trời mưa; “shall we” hỏi kế hoạch chung.
Chúng ta có thể chơi cờ ở nhà tôi.|We could play chess at my house.|“Could” đưa ra phương án khác.
Ý hay đấy, nhưng tôi hy vọng trời nắng.|Good idea, but I hope it's sunny.|“But” nối hai ý; “hope” diễn tả hy vọng.
Tôi sẽ mang theo nước uống cho cả nhóm.|I'll bring drinks for everyone.|“Bring” là mang theo; “for everyone” là cho cả nhóm.
Hẹn gặp bạn vào chiều thứ Bảy nhé.|See you on Saturday afternoon.|“See you” dùng để hẹn gặp; “on” đi với ngày cụ thể.
''',
    "a2-02-08": '''
Tháng trước tôi thử làm gốm lần đầu.|Last month, I tried making pottery for the first time.|“For the first time” là lần đầu; “tried making” là thử làm.
Bạn tôi rủ tôi đến một lớp học nhỏ.|My friend invited me to a small class.|“Invited me to” là rủ hoặc mời tôi đến.
Tôi hơi lo vì đây là lần đầu làm gốm.|I was a little nervous because it was my first time making pottery.|“Because” nêu lý do; “my first time” là lần đầu của tôi.
Giáo viên chỉ cho chúng tôi cách dùng đất sét.|The teacher showed us how to use the clay.|“Showed us how to” là chỉ cho chúng tôi cách làm.
Lúc đầu đất sét dính vào tay tôi.|At first, the clay stuck to my hands.|“At first” nghĩa là lúc đầu; “stuck” là quá khứ của “stick”.
Tôi làm một cái bát nhỏ.|I made a small bowl.|“Made” là quá khứ của “make”; “bowl” là cái bát.
Cái bát hơi méo nhưng vẫn giữ được hình dáng.|The bowl was a little uneven, but it held its shape.|“Held its shape” nghĩa là vẫn giữ được hình dáng.
Bạn tôi làm một chiếc cốc.|My friend made a cup.|“Made” kể việc đã làm; “cup” là chiếc cốc.
Chúng tôi cười vì hai món đồ trông khác nhau.|We laughed because our two pieces looked different.|“Because” nêu lý do cười; “looked different” là trông khác.
Giáo viên bảo không cần làm hoàn hảo.|The teacher said our work didn't have to be perfect.|“Didn't have to” nghĩa là không cần phải; “perfect” là hoàn hảo.
Tôi thấy thoải mái hơn sau lời cô nói.|I felt more relaxed after she said that.|“More relaxed” là thoải mái hơn; “after” chỉ thứ tự.
Tôi trang trí bát bằng những đường kẻ xanh.|I decorated my bowl with blue lines.|“Decorated ... with” là trang trí bằng.
Tôi chọn ba đường kẻ cho bát của mình.|I chose three lines for my bowl.|“Chose” là quá khứ của “choose”; “my bowl” là bát của tôi.
Sau buổi học, chúng tôi rửa tay thật kỹ.|After class, we washed our hands carefully.|“After class” chỉ thời điểm; “carefully” là cẩn thận.
Tôi về nhà với một bức ảnh của cái bát.|I went home with a photo of my bowl.|“Went home” là đã về nhà; “with” chỉ mang theo.
Cái bát cần thêm vài ngày để khô.|The bowl needed a few more days to dry.|“Needed ... to dry” nghĩa là cần thời gian để khô.
Tuần sau tôi quay lại nhận nó.|I went back to collect it the next week.|“Went back” là quay lại; “to collect” nêu mục đích.
Mẹ tôi đặt cái bát trên kệ.|My mother put the bowl on a shelf.|“Put” ở quá khứ không đổi dạng; “on a shelf” là trên kệ.
Tôi thấy vui mỗi lần nhìn thấy nó.|I feel happy whenever I see it.|“Whenever” nghĩa là mỗi khi; thì hiện tại nói cảm xúc lặp lại.
Tôi muốn thử một hoạt động mới khác vào tháng tới.|I want to try another new activity next month.|“Another” là một hoạt động khác; “next month” chỉ tháng tới.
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
