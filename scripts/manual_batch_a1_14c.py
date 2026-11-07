import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-14-06": '''
Buổi tối tôi ăn cơm cùng gia đình.|In the evening, I have dinner with my family.|“In the evening” chỉ buổi tối; “have dinner” là ăn tối.
Chúng tôi ăn lúc sáu giờ rưỡi.|We eat at six thirty.|“At” đứng trước giờ cụ thể.
Bố kể về ngày làm việc của mình.|My father talks about his day at work.|“Talks about” là kể về; “day at work” là ngày đi làm.
Tôi kể về giờ học ở trường.|I talk about my classes at school.|“Talk about” chỉ chủ đề câu chuyện; “classes” là các tiết học.
Sau bữa tối, tôi giúp dọn bàn.|After dinner, I help clear the table.|“Help clear” là giúp dọn; “after dinner” chỉ thời gian.
Tôi rửa bát cùng mẹ.|I wash the dishes with my mother.|“Wash the dishes” là rửa bát; “with” chỉ người cùng làm.
Em gái tôi đọc sách trên ghế sofa.|My younger sister reads on the sofa.|“Reads” đi với chủ ngữ số ít; “on the sofa” chỉ vị trí.
Bố tôi xem tin tức trên ti vi.|My father watches the news on television.|“Watches” đi với chủ ngữ số ít; “the news” là tin tức.
Tôi làm nốt bài tập về nhà.|I finish my homework.|“Finish” nghĩa là hoàn thành phần việc còn lại.
Tôi kiểm tra cặp sách cho ngày mai.|I check my schoolbag for tomorrow.|“For tomorrow” nêu ngày chuẩn bị; “check” là kiểm tra.
Tôi bỏ sách tiếng Anh vào cặp.|I put my English book in my bag.|“Put ... in” diễn tả cất sách vào trong cặp.
Bạn thường làm gì vào buổi tối?|What do you usually do in the evening?|“Usually” hỏi thói quen; “in the evening” chỉ thời gian.
Tôi thường nghe nhạc nhẹ.|I usually listen to quiet music.|“Listen to” là nghe; “usually” chỉ thường xuyên.
Thỉnh thoảng tôi gọi điện cho ông bà.|Sometimes I call my grandparents.|“Sometimes” chỉ tần suất thỉnh thoảng.
Tôi tắm trước giờ đi ngủ.|I take a shower before bed.|“Take a shower” là tắm; “before bed” là trước giờ ngủ.
Tôi đánh răng sau khi tắm.|I brush my teeth after my shower.|“After my shower” chỉ việc đánh răng xảy ra sau khi tắm.
Mẹ chúc tôi ngủ ngon.|My mother says good night to me.|“Says good night to” là chúc ai ngủ ngon.
Tôi tắt đèn lúc chín giờ.|I turn off the light at nine.|“Turn off” là tắt; “at nine” chỉ giờ.
Tôi đi ngủ sớm để mai dậy đúng giờ.|I go to bed early so I can get up on time tomorrow.|“So” nêu mục đích; “on time” là đúng giờ.
Buổi tối của tôi kết thúc yên bình.|My evening ends quietly.|“Quietly” bổ nghĩa cho “ends”, nghĩa là một cách yên bình.
''',
    "a1-14-07": '''
Bạn làm gì sau giờ học?|What do you do after school?|“What do you do” hỏi thói quen; “after school” chỉ thời gian.
Tôi chơi bóng với bạn.|I play ball with my friends.|“With my friends” chỉ người cùng chơi.
Em trai bạn làm gì vào buổi sáng?|What does your younger brother do in the morning?|“Does” đi với chủ ngữ số ít; động từ chính giữ “do”.
Em ấy đọc sách trước khi đi học.|He reads before school.|“Reads” đi với “he”; “before school” chỉ thời gian.
Mẹ bạn làm gì khi về nhà?|What does your mother do when she gets home?|“When” chỉ lúc mẹ về nhà; sau “does” dùng “do”.
Mẹ tôi chuẩn bị bữa tối.|She prepares dinner.|“Prepares” đi với chủ ngữ số ít; “dinner” là bữa tối.
Bố bạn có nấu ăn không?|Does your father cook?|“Does” dùng với “your father” số ít; “cook” giữ nguyên dạng.
Có, bố nấu súp vào thứ Bảy.|Yes, he makes soup on Saturdays.|“On Saturdays” nói thói quen vào các ngày thứ Bảy.
Bạn của bạn đi học bằng cách nào?|How does your friend get to school?|“How” hỏi cách đi; sau “does” dùng “get”.
Bạn ấy đi xe đạp đến trường.|My friend rides a bicycle to school.|“Rides” đi với chủ ngữ số ít; “to school” chỉ đích đến.
Ông bạn làm gì vào buổi chiều?|What does your grandfather do in the afternoon?|“In the afternoon” chỉ buổi chiều; “does ... do” hỏi hoạt động.
Ông tôi chăm sóc cây.|He takes care of his plants.|“Takes care of” là chăm sóc.
Bà bạn có xem ti vi buổi tối không?|Does your grandmother watch television in the evening?|Sau “does” dùng “watch” nguyên dạng.
Không, bà tôi thích nghe nhạc.|No, she prefers listening to music.|“Prefers” là thích hơn; “listening to music” là nghe nhạc.
Chị bạn làm gì trước khi ngủ?|What does your sister do before bed?|“Before bed” là trước giờ ngủ; “does ... do” hỏi hoạt động.
Chị ấy viết nhật ký.|She writes in her diary.|“Writes in her diary” là viết vào nhật ký.
Cả nhà bạn làm gì vào Chủ nhật?|What does your family do on Sundays?|“Your family” dùng như chủ ngữ số ít nên đi với “does”.
Chúng tôi đi thăm ông bà.|We visit our grandparents.|“Visit” là đến thăm; “our grandparents” là ông bà của chúng tôi.
Bạn có giúp bố mẹ dọn nhà không?|Do you help your parents clean the house?|Sau “help” có thể dùng động từ nguyên mẫu “clean”.
Có, tôi lau bàn và quét sàn.|Yes, I wipe the table and sweep the floor.|“And” nối hai việc nhà; “sweep” là quét.
''',
    "a1-14-08": '''
Tôi luôn đánh răng vào buổi sáng.|I always brush my teeth in the morning.|“Always” chỉ việc luôn xảy ra; đứng trước động từ chính.
Tôi thường ăn sáng ở nhà.|I usually have breakfast at home.|“Usually” chỉ thói quen thường xuyên; “at home” chỉ nơi.
Tôi hay đi bộ đến trường.|I often walk to school.|“Often” diễn tả tần suất nhiều lần.
Thỉnh thoảng tôi đi xe buýt.|I sometimes take the bus.|“Sometimes” nghĩa là thỉnh thoảng; “take the bus” là đi xe buýt.
Tôi hiếm khi đến trường muộn.|I rarely arrive at school late.|“Rarely” là hiếm khi; “late” là muộn.
Tôi không bao giờ bỏ bữa sáng.|I never skip breakfast.|“Never” nghĩa là không bao giờ; “skip breakfast” là bỏ bữa sáng.
Em tôi luôn mang theo chai nước.|My younger sibling always brings a water bottle.|“Always” đứng trước “brings”; “water bottle” là chai nước.
Mẹ tôi thường đọc sách buổi tối.|My mother usually reads in the evening.|“Usually” đứng trước “reads”; “in the evening” chỉ buổi tối.
Bố tôi đôi khi nấu bữa tối.|My father sometimes cooks dinner.|“Sometimes” chỉ việc thỉnh thoảng xảy ra.
Chúng tôi hiếm khi ăn tối muộn.|We rarely have dinner late.|“Rarely” là hiếm khi; “have dinner” là ăn tối.
Bạn có thường chơi bóng không?|Do you often play ball?|“Often” hỏi tần suất; “do you” tạo câu hỏi hiện tại đơn.
Có, tôi chơi bóng ba lần một tuần.|Yes, I play ball three times a week.|“Three times a week” nghĩa là ba lần mỗi tuần.
Bạn đi thư viện bao lâu một lần?|How often do you go to the library?|“How often” hỏi tần suất của một hành động.
Tôi đi thư viện mỗi thứ Sáu.|I go to the library every Friday.|“Every Friday” chỉ thói quen hằng tuần.
Tôi gọi cho ông bà hai lần một tuần.|I call my grandparents twice a week.|“Twice a week” nghĩa là hai lần mỗi tuần.
Chị tôi học tiếng Anh hằng ngày.|My sister studies English every day.|“Every day” chỉ tần suất mỗi ngày; “studies” đi với “sister”.
Chúng tôi thỉnh thoảng xem phim cùng nhau.|We sometimes watch movies together.|“Together” là cùng nhau; “sometimes” chỉ tần suất.
Tôi luôn kiểm tra bài tập trước khi ngủ.|I always check my homework before bed.|“Always” nói thói quen chắc chắn; “before bed” chỉ thời gian.
Vào cuối tuần, tôi thường dậy muộn hơn.|On weekends, I usually get up later.|“Usually” chỉ thường xuyên; “later” là muộn hơn.
Tôi chưa bao giờ đi ngủ lúc nửa đêm.|I never go to bed at midnight.|“Never” là không bao giờ; “at midnight” là lúc nửa đêm.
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
