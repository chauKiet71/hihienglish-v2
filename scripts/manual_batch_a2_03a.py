import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-02-15": '''
Tôi muốn viết về sở thích chơi đàn của mình.|I want to write about my hobby of playing the piano.|“Write about” là viết về; “playing the piano” gọi tên sở thích.
Tôi bắt đầu học đàn cách đây sáu tháng.|I started learning the piano six months ago.|“Started learning” là bắt đầu học; “ago” chỉ thời điểm trong quá khứ.
Tôi thích âm thanh của đàn piano.|I like the sound of the piano.|“The sound of” là âm thanh của một nhạc cụ.
Tôi thường tập sau bữa tối.|I usually practice after dinner.|“Usually” chỉ thói quen; “after dinner” chỉ thời điểm.
Nhưng gần đây tôi bỏ lỡ vài buổi tập.|But recently, I missed a few practice sessions.|“Recently” là gần đây; “missed” là đã bỏ lỡ.
Tôi cần một kế hoạch đơn giản hơn.|I need a simpler plan.|“Simpler” là dạng so sánh hơn của “simple”.
Tôi sẽ tập mười lăm phút thay vì một tiếng.|I'll practice for fifteen minutes instead of an hour.|“Instead of” diễn tả thay thế; “for” chỉ thời lượng.
Tôi tập vào ba ngày cố định mỗi tuần.|I practice on three set days each week.|“Three set days” là ba ngày cố định; “each week” chỉ chu kỳ.
Đó là thứ Hai, thứ Tư và thứ Sáu.|They are Monday, Wednesday, and Friday.|“They” thay cho ba ngày; liệt kê tên các thứ.
Tôi ghi giờ tập lên lịch treo tường.|I write my practice times on the wall calendar.|“Write ... on” nghĩa là ghi lên; “practice times” là các giờ tập.
Nếu có bài tập ở trường, tôi vẫn tập một bài ngắn.|If I have schoolwork, I still practice one short piece.|“If” nêu tình huống; “still” nghĩa là vẫn.
Tôi sẽ chọn bài dễ vào những ngày bận.|I'll choose an easy piece on busy days.|“I'll choose” nói kế hoạch; “on busy days” chỉ những ngày bận.
Cuối tuần, tôi có thể tập một bài mới.|On weekends, I can practice a new piece.|“Can” chỉ khả năng; “new piece” là bản nhạc mới.
Tôi nhờ chị nghe tôi đàn mỗi Chủ nhật.|I ask my sister to listen to me play every Sunday.|“Ask ... to” là nhờ ai; “listen to me play” là nghe tôi đàn.
Chị ấy sẽ nói cho tôi biết phần nào cần tập thêm.|She'll tell me which parts need more practice.|“Which parts” hỏi phần nào; “need more practice” là cần tập thêm.
Khi tập xong, tôi đánh dấu vào lịch.|When I finish practicing, I mark it on the calendar.|“When” chỉ lúc hoàn thành; “mark it” là đánh dấu.
Tôi không muốn bỏ cuộc chỉ vì một ngày bận.|I don't want to give up because of one busy day.|“Give up” là bỏ cuộc; “because of” đứng trước cụm danh từ.
Nếu lỡ một buổi, tôi sẽ tập lại vào hôm sau.|If I miss a session, I'll practice the next day.|“If” nêu điều kiện; “the next day” là hôm sau.
Mục tiêu của tôi là chơi trọn một bài trong vòng một tháng.|My goal is to play one whole piece within a month.|“Within a month” nghĩa là trong vòng một tháng; “whole piece” là cả bản nhạc.
Kế hoạch này giúp tôi giữ niềm vui với âm nhạc.|This plan helps me keep enjoying music.|“Helps me keep enjoying” là giúp tôi tiếp tục thấy thích.
''',
    "a2-03-01": '''
Cuối tuần này chúng ta có thể làm gì?|What could we do this weekend?|“Could” dùng để gợi ý khả năng; “this weekend” là cuối tuần này.
Tôi nghĩ chúng ta nên đi dã ngoại.|I think we should have a picnic.|“Should” đưa ra gợi ý; “have a picnic” là đi dã ngoại.
Công viên gần hồ có nhiều cây lớn.|The park by the lake has many large trees.|“By the lake” chỉ vị trí gần hồ; “has” đi với “park”.
Chúng ta có thể ngồi dưới bóng cây.|We could sit in the shade of a tree.|“Could” gợi ý; “in the shade” là dưới bóng râm.
Bạn muốn đi vào thứ Bảy hay Chủ nhật?|Would you rather go on Saturday or Sunday?|“Would you rather” hỏi muốn chọn phương án nào hơn.
Chủ nhật hợp với tôi hơn.|Sunday works better for me.|“Works better for me” nghĩa là phù hợp với tôi hơn.
Chúng ta sẽ mang đồ ăn từ nhà nhé?|Shall we bring food from home?|“Shall we” dùng để đề nghị cùng làm.
Tôi có thể làm bánh mì kẹp.|I can make sandwiches.|“Can” nói việc tôi có thể làm; “sandwiches” là bánh mì kẹp.
Tôi sẽ mang trái cây và nước uống.|I'll bring fruit and drinks.|“I'll bring” diễn tả lời nhận mang đồ.
Chúng ta nên kiểm tra dự báo thời tiết trước.|We should check the weather forecast first.|“Should” nêu việc nên làm; “first” là trước tiên.
Nếu trời mưa, chúng ta có thể đi xem phim.|If it rains, we could go to the cinema.|“If” nêu điều kiện; “could” đưa ra phương án khác.
Tôi cũng muốn mời Linh đi cùng.|I'd also like to invite Linh.|“I'd like to” diễn tả mong muốn; “also” là cũng.
Linh thích các hoạt động ngoài trời.|Linh enjoys outdoor activities.|“Outdoor activities” là các hoạt động ngoài trời.
Tôi sẽ nhắn tin hỏi bạn ấy.|I'll send her a message to ask.|“To ask” nêu mục đích nhắn tin; “her” chỉ Linh.
Chúng ta có nên mang theo một quả bóng không?|Should we bring a ball too?|“Should we” hỏi ý kiến; “too” là thêm nữa.
Có, chúng ta có thể chơi sau bữa trưa.|Yes, we can play after lunch.|“After lunch” chỉ thời điểm; “can” chỉ khả năng.
Tôi thích kế hoạch này vì không tốn nhiều tiền.|I like this plan because it doesn't cost much.|“Because” nêu lý do; “doesn't cost much” là không tốn nhiều.
Chúng ta sẽ có thời gian trò chuyện cùng nhau.|We'll have time to talk together.|“Have time to” nghĩa là có thời gian để làm gì.
Tôi mong đến Chủ nhật rồi.|I'm looking forward to Sunday.|“Look forward to” diễn tả mong chờ.
Hãy chốt giờ và điểm hẹn trước tối thứ Sáu.|Let's decide on a time and meeting place by Friday evening.|“By Friday evening” nghĩa là chậm nhất tối thứ Sáu.
''',
    "a2-03-02": '''
Bạn có rảnh vào cuối tuần này không?|Are you free this weekend?|“Are you free” hỏi có thời gian rảnh không.
Tôi bận sáng thứ Bảy nhưng rảnh buổi chiều.|I'm busy on Saturday morning but free in the afternoon.|“But” nối hai khoảng thời gian trái ngược.
Bạn sẽ rảnh từ mấy giờ?|What time will you be free?|“What time” hỏi mốc bắt đầu rảnh; “will” nói về thời gian sắp tới.
Tôi rảnh từ hai giờ.|I'm free from two o'clock.|“From two o'clock” là bắt đầu từ hai giờ.
Bạn có thể gặp tôi lúc ba giờ không?|Can you meet me at three?|“Can you” hỏi khả năng sắp xếp; “at three” chỉ giờ.
Ba giờ được, nhưng tôi phải về trước sáu giờ.|Three works, but I have to be home before six.|“Have to” diễn tả việc phải làm; “before six” là trước sáu giờ.
Vậy chúng ta có khoảng ba tiếng.|So we have about three hours.|“So” nêu kết quả; “about” là khoảng.
Chủ nhật bạn có lịch gì không?|Do you have any plans for Sunday?|“Any plans” hỏi có kế hoạch nào không.
Tôi sẽ thăm ông bà vào buổi sáng.|I'm going to visit my grandparents in the morning.|“Be going to” nói kế hoạch đã định.
Buổi chiều Chủ nhật tôi chưa có kế hoạch.|I don't have plans for Sunday afternoon yet.|“Yet” nghĩa là chưa, dùng ở cuối câu phủ định.
Bạn muốn đi bảo tàng khi nào?|When would you like to go to the museum?|“When” hỏi thời điểm; “would you like to” lịch sự.
Tôi thích chiều thứ Bảy hơn.|I'd prefer Saturday afternoon.|“I'd prefer” nghĩa là tôi muốn chọn hơn.
Bảo tàng đóng cửa lúc mấy giờ?|What time does the museum close?|“Does” đi với “museum” số ít; “close” là đóng cửa.
Nó đóng cửa lúc năm giờ.|It closes at five o'clock.|“Closes” thêm “-s” vì chủ ngữ “it” số ít.
Nếu gặp lúc ba giờ, chúng ta còn hai tiếng.|If we meet at three, we'll have two hours.|“If” nêu điều kiện; “we'll have” nói kết quả.
Hai tiếng có đủ để xem triển lãm không?|Is two hours enough to see the exhibition?|“Enough to” nghĩa là đủ để làm việc gì.
Có lẽ đủ, nếu chúng ta đi thẳng đến đó.|Probably, if we go straight there.|“Go straight there” là đi thẳng đến nơi đó.
Tôi sẽ mua vé trực tuyến trước.|I'll buy the tickets online first.|“I'll” nói dự định; “online” là qua mạng.
Tôi sẽ đợi bạn ở cổng chính.|I'll wait for you at the main entrance.|“Wait for you” là chờ bạn; “main entrance” là cổng chính.
Hẹn gặp bạn lúc ba giờ chiều thứ Bảy.|See you at three on Saturday afternoon.|“See you” dùng để hẹn; “at” chỉ giờ và “on” chỉ ngày.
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
