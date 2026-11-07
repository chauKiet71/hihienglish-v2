import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-01-06": '''
Tôi thường dậy trước bảy giờ.|I usually get up before seven.|“Usually” chỉ thói quen; “before seven” là trước bảy giờ.
Tôi luôn uống nước sau khi thức dậy.|I always drink water after I wake up.|“Always” nghĩa là luôn; “after” chỉ thứ tự.
Tôi ăn sáng ở nhà vào hầu hết các ngày.|I have breakfast at home most days.|“Most days” là hầu hết các ngày; “have breakfast” là ăn sáng.
Tôi đôi khi mua bánh mì trên đường đi học.|I sometimes buy a sandwich on my way to school.|“Sometimes” chỉ đôi khi; “on my way to” là trên đường đến.
Tôi thường đi xe buýt đến trường.|I usually take the bus to school.|“Take the bus” diễn tả đi bằng xe buýt.
Tôi hiếm khi đến lớp muộn.|I rarely arrive late for class.|“Rarely” là hiếm khi; “arrive late” là đến muộn.
Tôi kiểm tra thời khóa biểu trước tiết học đầu tiên.|I check my timetable before the first class.|“Check” là kiểm tra; “before” chỉ thời điểm.
Tôi ghi chép khi giáo viên giải thích bài.|I take notes when the teacher explains the lesson.|“Take notes” là ghi chép; “when” chỉ lúc việc xảy ra.
Tôi thường hỏi khi chưa hiểu.|I usually ask questions when I don't understand.|“When I don't understand” nói trường hợp tôi hỏi.
Giữa các tiết học, tôi nói chuyện với bạn.|Between classes, I talk to my friends.|“Between classes” nghĩa là giữa các tiết học.
Tôi ăn trưa ở trường ba lần một tuần.|I have lunch at school three times a week.|“Three times a week” chỉ tần suất mỗi tuần.
Buổi chiều tôi thường học thêm hai tiết.|I usually have two more classes in the afternoon.|“Two more classes” là thêm hai tiết; “in the afternoon” chỉ buổi chiều.
Sau giờ học, tôi về thẳng nhà.|After school, I go straight home.|“Go straight home” nghĩa là về thẳng nhà.
Tôi nghỉ ngơi một lát rồi làm bài tập.|I rest for a while and then do my homework.|“Then” nối việc tiếp theo; “for a while” là một lát.
Tôi giúp mẹ chuẩn bị bữa tối.|I help my mother prepare dinner.|Sau “help” có thể dùng động từ nguyên mẫu “prepare”.
Chúng tôi thường ăn tối cùng nhau.|We usually have dinner together.|“Together” nhấn mạnh mọi người ăn cùng nhau.
Tôi ít khi xem tivi vào buổi tối.|I don't often watch TV in the evening.|“Don't often” diễn tả tần suất thấp.
Tôi thường đọc sách khoảng nửa tiếng.|I often read for about half an hour.|“For about half an hour” chỉ khoảng thời gian đọc.
Trước khi ngủ, tôi đặt báo thức.|Before I go to bed, I set my alarm.|“Before” nối việc đặt báo thức với giờ đi ngủ.
Những thói quen này giúp ngày của tôi có trật tự.|These habits help me keep my day organized.|“These habits” là những thói quen này; “help me keep” là giúp duy trì.
''',
    "a2-01-07": '''
Ngày thường tôi dậy lúc sáu giờ.|On weekdays, I get up at six.|“On weekdays” là vào ngày trong tuần; “at six” chỉ giờ.
Cuối tuần tôi dậy muộn hơn một tiếng.|On weekends, I get up an hour later.|“An hour later” so sánh thời gian dậy muộn hơn một tiếng.
Tôi phải đến trường vào thứ Hai.|I have to go to school on Mondays.|“Have to” diễn tả việc phải làm; “on Mondays” chỉ các thứ Hai.
Vào thứ Bảy, tôi có thể ở nhà.|On Saturdays, I can stay at home.|“Can” chỉ khả năng hoặc sự cho phép; “on Saturdays” là các thứ Bảy.
Tôi ăn sáng nhanh vào ngày đi học.|I have a quick breakfast on school days.|“Quick breakfast” là bữa sáng nhanh; “on” đi với ngày.
Vào Chủ nhật, gia đình tôi ăn sáng thong thả.|On Sundays, my family has a relaxed breakfast.|“Relaxed breakfast” diễn tả bữa sáng không vội.
Ngày thường tôi đi xe buýt đến trường.|On weekdays, I take the bus to school.|“Take the bus” là đi xe buýt; “to school” chỉ điểm đến.
Cuối tuần tôi thường đi bộ trong công viên.|On weekends, I often walk in the park.|“Often” chỉ thường xuyên; “in the park” là trong công viên.
Tôi bận hơn vào buổi sáng ngày thường.|I am busier on weekday mornings.|“Busier” là dạng so sánh hơn của “busy”.
Buổi sáng cuối tuần của tôi yên tĩnh hơn.|My weekend mornings are quieter.|“Quieter” là yên tĩnh hơn; “are” đi với “mornings” số nhiều.
Tôi làm bài tập sau giờ học.|I do my homework after school.|“After school” chỉ thời điểm sau khi tan học.
Tôi thường chơi bóng với bạn vào thứ Bảy.|I usually play football with my friends on Saturdays.|“On Saturdays” cho biết hoạt động lặp lại mỗi thứ Bảy.
Ngày thường tôi ăn trưa ở căng tin.|I have lunch in the cafeteria on weekdays.|“In the cafeteria” chỉ địa điểm ăn trưa.
Cuối tuần tôi ăn trưa cùng ông bà.|On weekends, I have lunch with my grandparents.|“With my grandparents” nói người cùng ăn.
Tôi ngủ sớm vào tối Chủ nhật.|I go to bed early on Sunday nights.|“Go to bed early” là đi ngủ sớm; “on” đi với tối cụ thể.
Tôi thường thức khuya hơn vào tối thứ Bảy.|I often stay up later on Saturday nights.|“Stay up later” nghĩa là thức khuya hơn.
Tôi thích sự bận rộn của ngày đi học.|I like the busy pace of school days.|“Busy pace” diễn tả nhịp sinh hoạt bận rộn.
Tôi cũng thích thời gian rảnh cuối tuần.|I also enjoy my free time on weekends.|“Also” nghĩa là cũng; “free time” là thời gian rảnh.
Hai kiểu ngày đều có điều tôi mong chờ.|I look forward to something on both kinds of days.|“Look forward to” nghĩa là mong chờ; “both” là cả hai.
Cuối tuần giúp tôi sẵn sàng cho tuần mới.|The weekend helps me get ready for the new week.|“Helps me get ready” là giúp tôi chuẩn bị sẵn sàng.
''',
    "a2-01-08": '''
Sáng nay tôi gặp một chuyện bất ngờ.|Something unexpected happened to me this morning.|“Unexpected” là bất ngờ; “happened to me” là xảy ra với tôi.
Chuông báo thức đã không reo.|My alarm didn't go off.|Sau “didn't” dùng “go”; “go off” nghĩa là chuông reo.
Tôi thức dậy muộn hơn mọi ngày.|I woke up later than usual.|“Later than usual” là muộn hơn thường lệ; “woke” là quá khứ.
Tôi vội mặc quần áo và ra khỏi nhà.|I got dressed quickly and left the house.|“Got dressed” là mặc quần áo; “left” là đã rời đi.
Ngay lúc đó trời bắt đầu mưa.|Just then, it started to rain.|“Just then” chỉ đúng lúc ấy; “started to rain” là bắt đầu mưa.
Tôi quên mang ô.|I forgot to bring an umbrella.|“Forgot to bring” là quên mang theo.
Một người hàng xóm cho tôi mượn ô.|A neighbor lent me an umbrella.|“Lent” là quá khứ của “lend”, nghĩa là cho mượn.
Tôi cảm ơn cô ấy trước khi chạy đến trạm xe.|I thanked her before running to the bus stop.|“Thanked” là đã cảm ơn; “before running” chỉ thứ tự.
Nhưng xe buýt đã đi mất rồi.|But the bus was already gone.|“Was already gone” diễn tả xe đã đi mất khi tôi tới.
Tôi gọi điện cho bố để nhờ giúp.|I called my father for help.|“Called” là đã gọi; “for help” nêu mục đích.
Bố bảo tôi chờ ở cửa hàng gần đó.|He told me to wait at a nearby shop.|“Told me to wait” là bảo tôi chờ; “nearby” là gần đó.
Tôi mua một chai nước trong khi chờ.|I bought a bottle of water while I waited.|“While” nối hai việc diễn ra cùng lúc; “bought” là đã mua.
Bố đến sau mười phút.|My father arrived ten minutes later.|“Ten minutes later” là mười phút sau.
Chúng tôi đi đường khác để tránh xe cộ đông đúc.|We took another route to avoid the traffic.|“To avoid” nêu mục đích; “another route” là đường khác.
Tôi đến trường đúng lúc chuông vào lớp reo.|I reached school just as the bell rang.|“Just as” diễn tả hai việc xảy ra gần như cùng lúc.
Tôi không bị muộn, thật may mắn.|Luckily, I wasn't late.|“Luckily” nghĩa là may mắn thay; “wasn't” là phủ định quá khứ.
Mưa tạnh trước giờ nghỉ.|The rain stopped before break time.|“Stopped” là đã tạnh; “before” chỉ thời điểm trước giờ nghỉ.
Tôi trả ô cho người hàng xóm sau giờ học.|I returned the umbrella to my neighbor after school.|“Returned ... to” là trả lại cho ai; “after school” là sau giờ học.
Cô ấy mỉm cười và hỏi: “Cháu có kịp giờ không?”|She smiled and asked, “Did you get there on time?”|“Did” mở câu hỏi quá khứ; “on time” nghĩa là đúng giờ.
Ngày hôm đó làm tôi nhớ phải kiểm tra báo thức.|That day reminded me to check my alarm.|“Reminded me to” là nhắc tôi làm gì.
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
