import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a2-01-12": '''
Hãy đọc câu chuyện về một ngày của Nam.|Read the story about Nam's day.|“About” chỉ chủ đề câu chuyện; “Nam's” chỉ sở hữu.
Sáng qua Nam dậy lúc sáu giờ rưỡi.|Yesterday morning, Nam got up at half past six.|“Got up” là đã dậy; “half past six” là sáu giờ rưỡi.
Cậu ấy ăn sáng trước khi đến trường.|He had breakfast before going to school.|“Before going” chỉ việc ăn diễn ra trước khi đi học.
Nam mang theo một quyển sách mới.|Nam took a new book with him.|“Took ... with him” là mang theo bên mình.
Trên xe buýt, cậu ấy đọc được mười trang.|On the bus, he read ten pages.|“Read” ở quá khứ viết giống hiện tại; “on the bus” là trên xe.
Nam gặp cô giáo ở cổng trường.|Nam met his teacher at the school gate.|“Met” là quá khứ của “meet”; “at” chỉ địa điểm.
Cô giáo hỏi cậu ấy có thích sách không.|His teacher asked if he liked the book.|“Asked if” thuật lại câu hỏi có hoặc không.
Nam nói câu chuyện rất thú vị.|Nam said the story was very interesting.|“Said” là đã nói; “interesting” mô tả câu chuyện.
Tiết học đầu tiên bắt đầu lúc tám giờ.|The first class began at eight.|“Began” là quá khứ của “begin”; “at eight” chỉ giờ.
Nam học khoa học vào buổi sáng.|Nam studied science in the morning.|“Studied” kể môn đã học; “in the morning” chỉ buổi sáng.
Buổi trưa, cậu ấy ăn cơm với bạn.|At noon, he had lunch with his friends.|“At noon” là buổi trưa; “with” chỉ người cùng ăn.
Buổi chiều, lớp của Nam trồng cây trong sân.|In the afternoon, Nam's class planted trees in the yard.|“Planted” là đã trồng; “in the yard” chỉ vị trí.
Nam đào một hố nhỏ cho cây.|Nam dug a small hole for a tree.|“Dug” là quá khứ của “dig”; “for” nêu mục đích.
Bạn của cậu ấy tưới cây sau khi trồng.|His friend watered the tree after planting it.|“After planting it” là sau khi trồng cây.
Trời nắng nhưng không quá nóng.|It was sunny but not too hot.|“But” nối hai ý; “not too hot” là không quá nóng.
Nam rửa tay trước khi trở lại lớp.|Nam washed his hands before going back to class.|“Before going back” là trước khi quay lại lớp.
Sau giờ học, cậu ấy đến thư viện.|After school, he went to the library.|“Went” là quá khứ của “go”; “after school” chỉ thời điểm.
Cậu ấy mượn thêm một cuốn sách về cây.|He borrowed another book about trees.|“Another” là thêm một cuốn khác; “about trees” chỉ nội dung.
Nam về đến nhà lúc năm giờ.|Nam got home at five.|“Got home” là về tới nhà; “at five” chỉ giờ.
Cậu ấy kể cho mẹ nghe về cái cây mình trồng.|He told his mother about the tree he planted.|“Told ... about” là kể cho ai về việc gì.
''',
    "a2-01-13": '''
Tối qua bạn làm gì?|What did you do last night?|“Did” mở câu hỏi về việc đã xảy ra tối qua.
Tôi đã nấu bữa tối cùng chị gái.|I cooked dinner with my older sister.|“Cooked” kể việc đã làm; “with” chỉ người cùng làm.
Hai bạn đã nấu món gì?|What did you two make?|Sau “did” dùng “make” nguyên mẫu; “you two” là hai bạn.
Chúng tôi làm súp rau và cơm.|We made vegetable soup and rice.|“Made” là quá khứ của “make”.
Bạn có nấu ăn mỗi tối không?|Do you cook every evening?|“Do you” hỏi thói quen; “every evening” là mỗi tối.
Không, tôi thường chỉ nấu vào cuối tuần.|No, I usually cook only on weekends.|“Usually” chỉ tần suất; “only” nhấn mạnh chỉ cuối tuần.
Vậy ngày thường bạn làm gì sau bữa tối?|What do you do after dinner on weekdays, then?|“On weekdays” là ngày thường; “then” nối câu hỏi với ý trước.
Tôi thường làm bài tập rồi đọc sách.|I usually do my homework and then read.|“Then” chỉ việc đọc xảy ra sau khi làm bài.
Tối qua bạn có đọc sách không?|Did you read last night?|“Did” báo quá khứ; “read” giữ nguyên dạng sau “did”.
Không, tôi xem một bộ phim với cả nhà.|No, I watched a movie with my family.|“Watched” là đã xem; “with” nói người xem cùng.
Phim kết thúc lúc mấy giờ?|What time did the movie end?|“What time” hỏi giờ; sau “did” dùng “end”.
Phim kết thúc lúc chín giờ rưỡi.|It ended at half past nine.|“Ended” là đã kết thúc; “half past nine” là chín giờ rưỡi.
Sau đó bạn đi ngủ luôn à?|Did you go to bed right after that?|“Right after that” nghĩa là ngay sau đó.
Chưa, tôi còn gọi điện cho bà.|Not yet. I called my grandmother first.|“Not yet” là chưa; “first” chỉ việc làm trước khi ngủ.
Bạn có thường gọi cho bà không?|Do you call her often?|“Often” hỏi tần suất; “her” thay cho bà.
Có, tôi gọi cho bà hai lần một tuần.|Yes, I call her twice a week.|“Twice a week” nghĩa là hai lần mỗi tuần.
Tối nay bạn định làm gì?|What are you going to do tonight?|“Be going to” hỏi kế hoạch sắp tới.
Tôi sẽ học bài kiểm tra ngày mai.|I am going to study for tomorrow's test.|“Am going to” nói dự định; “tomorrow's” chỉ bài kiểm tra ngày mai.
Chúc bạn học tốt nhé.|Good luck with your studying.|“Good luck with” dùng để chúc ai thuận lợi với việc đang làm.
Cảm ơn, mai tôi sẽ kể bạn nghe kết quả.|Thanks. I'll tell you how it went tomorrow.|“I'll tell you” là sẽ kể; “how it went” hỏi việc diễn ra thế nào.
''',
    "a2-01-14": '''
Ngày thường của tôi bắt đầu sớm hơn cuối tuần.|My weekdays start earlier than my weekends.|“Earlier than” so sánh thời điểm bắt đầu.
Tôi dậy lúc sáu giờ vào các ngày đi học.|I get up at six on school days.|“On school days” là những ngày đi học; “at” chỉ giờ.
Vào Chủ nhật, tôi thường ngủ đến tám giờ.|On Sundays, I usually sleep until eight.|“Until eight” nghĩa là cho đến tám giờ.
Ngày thường tôi ăn sáng khá nhanh.|I have breakfast quite quickly on weekdays.|“Quite quickly” diễn tả ăn khá nhanh.
Cuối tuần tôi có thời gian ăn cùng cả nhà.|On weekends, I have time to eat with my whole family.|“Have time to” là có thời gian làm gì.
Tôi đi học năm ngày một tuần.|I go to school five days a week.|“Five days a week” chỉ tần suất mỗi tuần.
Thứ Bảy tôi thường chơi bóng rổ ở công viên.|On Saturdays, I usually play basketball in the park.|“On Saturdays” chỉ thói quen mỗi thứ Bảy.
Tôi thích cả hai kiểu ngày vì những lý do khác nhau.|I like both kinds of days for different reasons.|“Both” là cả hai; “for different reasons” là vì những lý do khác nhau.
Nhưng thứ Bảy tuần trước không giống mọi khi.|But last Saturday was different from usual.|“Was different from” là khác với; “last Saturday” chỉ thứ Bảy đã qua.
Trời bất ngờ đổ mưa khi tôi đang chơi bóng.|It suddenly started raining while I was playing basketball.|“While I was playing” mô tả hành động đang diễn ra khi trời mưa.
Các bạn tôi chạy đến mái hiên gần đó.|My friends ran to a nearby shelter.|“Ran” là quá khứ của “run”; “nearby” là gần đó.
Tôi để quên chai nước ở sân bóng.|I left my water bottle on the court.|“Left” ở đây nghĩa là để quên; “on the court” là trên sân.
Một người bạn đã quay lại lấy giúp tôi.|A friend went back to get it for me.|“Went back” là quay lại; “for me” là giúp tôi.
Chúng tôi chờ khoảng mười phút cho mưa tạnh.|We waited about ten minutes for the rain to stop.|“Waited ... for” là chờ; “to stop” là tạnh.
Mưa tạnh nhưng mặt sân vẫn ướt.|The rain stopped, but the court was still wet.|“But” nối hai ý trái ngược; “still” nghĩa là vẫn.
Vì thế chúng tôi không chơi tiếp.|So we didn't keep playing.|“So” nêu kết quả; “didn't” phủ định quá khứ.
Chúng tôi đến quán nước gần công viên.|We went to a café near the park.|“Went to” là đã đến; “near” chỉ vị trí.
Tôi uống nước cam và trò chuyện với các bạn.|I had orange juice and talked with my friends.|“Had” chỉ đã uống; “talked with” là trò chuyện cùng.
Ngày hôm ấy không đúng kế hoạch nhưng vẫn vui.|That day didn't go as planned, but it was still fun.|“Didn't go as planned” nghĩa là không diễn ra đúng kế hoạch.
Tôi sẽ kiểm tra dự báo thời tiết trước lần chơi sau.|I'll check the weather forecast before we play next time.|“I'll check” nói dự định tương lai; “next time” là lần tới.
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
