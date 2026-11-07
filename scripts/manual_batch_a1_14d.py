import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-14-09": '''
Hãy nhìn lịch hoạt động của tôi.|Look at my daily schedule.|“Daily schedule” là lịch sinh hoạt hằng ngày; “look at” là xem.
Tôi thức dậy lúc sáu giờ.|I wake up at six.|“At six” chỉ giờ cụ thể; “wake up” là thức dậy.
Tôi đánh răng lúc sáu giờ mười.|I brush my teeth at six ten.|“At six ten” chỉ sáu giờ mười phút.
Tôi ăn sáng lúc sáu giờ rưỡi.|I have breakfast at six thirty.|“Have breakfast” là ăn sáng; “six thirty” là sáu rưỡi.
Việc nào xảy ra trước bữa sáng?|What happens before breakfast?|“Before breakfast” hỏi việc xảy ra trước bữa sáng.
Tôi đánh răng trước bữa sáng.|I brush my teeth before breakfast.|“Before” chỉ thứ tự thời gian.
Tôi rời nhà lúc bảy giờ.|I leave home at seven.|“Leave home” là rời nhà; “at seven” chỉ giờ.
Tôi đến trường lúc bảy giờ mười lăm.|I get to school at seven fifteen.|“Get to school” là đến trường; “seven fifteen” là bảy giờ mười lăm.
Tôi ăn trưa lúc mười hai giờ.|I have lunch at twelve.|“Have lunch” là ăn trưa; “at twelve” chỉ giờ.
Tôi về nhà lúc ba giờ.|I get home at three.|“Get home” là về đến nhà, không cần “to” trước “home”.
Tôi làm bài tập lúc bốn giờ.|I do my homework at four.|“Do homework” là làm bài tập; “at four” chỉ giờ.
Việc nào xảy ra sau khi về nhà?|What happens after I get home?|“After” hỏi việc xảy ra sau khi về đến nhà.
Tôi làm bài tập sau khi về nhà.|I do my homework after I get home.|“After” nối hai việc theo trình tự.
Tôi chơi bóng lúc năm giờ.|I play ball at five.|“At five” chỉ năm giờ; “play ball” là chơi bóng.
Tôi ăn tối lúc sáu giờ.|I have dinner at six.|“Have dinner” là ăn tối; “at six” chỉ giờ.
Tôi tắm lúc bảy giờ.|I take a shower at seven.|“Take a shower” là tắm; “at seven” chỉ giờ.
Tôi đọc sách lúc tám giờ.|I read a book at eight.|“At eight” chỉ tám giờ; “a book” là một cuốn sách.
Tôi đi ngủ lúc chín giờ.|I go to bed at nine.|“Go to bed” là đi ngủ; “at nine” chỉ giờ.
Hãy sắp xếp các việc từ sáng đến tối.|Put the activities in order from morning to night.|“In order” là theo thứ tự; “from ... to ...” chỉ khoảng thời gian.
Đi ngủ là việc cuối cùng trong lịch.|Going to bed is the last activity on the schedule.|“Going to bed” là danh động từ làm chủ ngữ; “last” là cuối cùng.
''',
    "a1-14-10": '''
Đây là lịch sinh hoạt hằng ngày của tôi.|This is my daily routine.|“Daily routine” là lịch sinh hoạt hằng ngày.
Tôi thường dậy lúc sáu giờ.|I usually get up at six.|“Usually” chỉ thói quen; “get up” là dậy khỏi giường.
Tôi rửa mặt và đánh răng.|I wash my face and brush my teeth.|“And” nối hai việc làm buổi sáng.
Sau đó tôi ăn sáng với gia đình.|Then I have breakfast with my family.|“Then” chỉ việc tiếp theo; “with” chỉ người cùng ăn.
Tôi đi học bằng xe đạp.|I ride my bicycle to school.|“Ride ... to” chỉ đi xe đạp đến nơi nào.
Giờ học bắt đầu lúc bảy rưỡi.|Classes start at seven thirty.|“Classes” số nhiều đi với “start”; “at” chỉ giờ.
Buổi sáng tôi học Toán và tiếng Anh.|In the morning, I study math and English.|“In the morning” chỉ buổi sáng; “and” nối hai môn.
Tôi ăn trưa ở trường.|I have lunch at school.|“At school” chỉ địa điểm ăn trưa.
Sau giờ nghỉ, tôi học Khoa học.|After the break, I study science.|“After the break” chỉ thứ tự thời gian.
Tôi về nhà lúc ba giờ.|I get home at three.|“Get home” là về đến nhà; “at three” chỉ giờ.
Tôi nghỉ một lát khi về nhà.|I rest for a while when I get home.|“For a while” nghĩa là một lát; “when” chỉ lúc.
Tôi làm bài tập trước khi chơi.|I do my homework before I play.|“Before” nối hai hành động theo thứ tự.
Buổi chiều tôi chơi với em trai.|In the afternoon, I play with my younger brother.|“In the afternoon” chỉ buổi chiều.
Tôi giúp mẹ dọn bàn lúc sáu giờ.|I help my mother set the table at six.|“Help ... set” là giúp bày bàn; “at six” chỉ giờ.
Chúng tôi ăn tối cùng nhau.|We have dinner together.|“Together” là cùng nhau; “have dinner” là ăn tối.
Sau bữa tối tôi đọc sách.|After dinner, I read a book.|“After dinner” chỉ việc xảy ra sau bữa tối.
Tôi chuẩn bị cặp cho ngày hôm sau.|I prepare my bag for the next day.|“For the next day” nêu mục đích chuẩn bị.
Tôi tắm rồi đánh răng.|I take a shower and then brush my teeth.|“And then” nối hai hành động theo thứ tự.
Tôi đi ngủ lúc chín giờ.|I go to bed at nine.|“Go to bed” là đi ngủ; “at nine” chỉ giờ.
Cuối tuần, lịch sinh hoạt của tôi khác một chút.|On weekends, my routine is a little different.|“A little different” nghĩa là hơi khác; “on weekends” chỉ cuối tuần.
''',
    "a1-14-11": '''
Tôi nghe thấy cụm từ “wake up”.|I hear the phrase “wake up”.|“Wake up” nghĩa là thức dậy; “phrase” là cụm từ.
Người nói thức dậy lúc sáu giờ.|The speaker wakes up at six.|“Wakes up” đi với chủ ngữ số ít; “at six” chỉ giờ.
Tôi nghe thấy cụm từ “get up”.|I hear the phrase “get up”.|“Get up” là dậy khỏi giường.
Em trai người nói dậy muộn.|The speaker's younger brother gets up late.|“Gets up” đi với chủ ngữ số ít; “late” là muộn.
Tôi nghe thấy cụm từ “go to bed”.|I hear the phrase “go to bed”.|“Go to bed” là đi ngủ.
Người nói đi ngủ lúc chín giờ.|The speaker goes to bed at nine.|“Goes to bed” đi với chủ ngữ số ít.
Tôi nghe thấy từ “sleep”.|I hear the word “sleep”.|“Sleep” là ngủ; “word” là một từ.
Em gái ngủ rất ngon.|The younger sister sleeps well.|“Sleeps” đi với chủ ngữ số ít; “well” chỉ cách ngủ.
Tôi nghe thấy từ “breakfast”.|I hear the word “breakfast”.|“Breakfast” là bữa sáng.
Người nói ăn sáng ở nhà.|The speaker has breakfast at home.|“Has breakfast” nghĩa là ăn sáng; “at home” chỉ nơi.
Tôi nghe thấy từ “bread”.|I hear the word “bread”.|“Bread” là bánh mì, thường không đếm được.
Người nói ăn bánh mì vào bữa sáng.|The speaker has bread for breakfast.|“For breakfast” chỉ món ăn trong bữa sáng.
Tôi nghe thấy từ “egg”.|I hear the word “egg”.|“Egg” là trứng; một quả trứng là “an egg”.
Người nói ăn một quả trứng.|The speaker eats an egg.|“An” đứng trước “egg”; “eats” đi với chủ ngữ số ít.
Tôi nghe thấy từ “milk”.|I hear the word “milk”.|“Milk” là sữa, danh từ không đếm được.
Người nói uống một cốc sữa.|The speaker drinks a glass of milk.|“A glass of” chỉ một cốc; “drinks” đi với chủ ngữ số ít.
Tôi nghe thấy giờ “seven thirty”.|I hear the time “seven thirty”.|“Seven thirty” là bảy giờ ba mươi hoặc bảy rưỡi.
Người nói ăn sáng lúc bảy rưỡi.|The speaker has breakfast at seven thirty.|“At” đứng trước giờ cụ thể.
Hãy chọn hình người đang ăn sáng.|Choose the picture of the person having breakfast.|“Having breakfast” bổ nghĩa cho người trong hình.
Hãy viết giờ đi ngủ mà bạn nghe thấy.|Write the bedtime you hear.|“Bedtime” là giờ đi ngủ; “you hear” chỉ thông tin cần nghe.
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
