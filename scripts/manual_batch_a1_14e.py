import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-14-12": '''
Hãy đọc đoạn văn về buổi sáng của Bình.|Read the passage about Binh's morning.|“About” nêu chủ đề; “Binh's” chỉ buổi sáng của Bình.
Bình thức dậy lúc sáu giờ.|Binh wakes up at six.|“Wakes up” đi với chủ ngữ số ít; “at six” chỉ giờ.
Bình ăn sáng lúc mấy giờ?|What time does Binh have breakfast?|Sau “does”, động từ chính giữ dạng “have”.
Bình ăn sáng lúc sáu rưỡi.|Binh has breakfast at six thirty.|“Has breakfast” là ăn sáng; “six thirty” là sáu rưỡi.
Hãy chọn món Bình ăn sáng.|Choose what Binh eats for breakfast.|“What Binh eats” là món Bình ăn; “for breakfast” chỉ bữa sáng.
Bình ăn bánh mì và trứng.|Binh has bread and eggs.|“And” nối hai món; “has” là ăn trong ngữ cảnh bữa sáng.
Bình đến trường bằng cách nào?|How does Binh get to school?|“How” hỏi cách đi; sau “does” dùng “get”.
Bình đi bộ đến trường.|Binh walks to school.|“Walks” đi với chủ ngữ số ít; “to school” chỉ đích đến.
Hãy đọc thẻ thông tin của mẹ Bình.|Read Binh's mother's information card.|Hai dấu sở hữu cho biết thẻ của mẹ Bình.
Mẹ Bình đi làm bằng xe buýt.|Binh's mother goes to work by bus.|“By bus” chỉ phương tiện; “goes” đi với chủ ngữ số ít.
Mẹ Bình rời nhà lúc mấy giờ?|What time does Binh's mother leave home?|“What time” hỏi giờ rời nhà; sau “does” dùng “leave”.
Bà ấy rời nhà lúc bảy giờ.|She leaves home at seven.|“Leaves” đi với “she”; “at seven” chỉ giờ.
Ai rời nhà trước?|Who leaves home first?|“Who” hỏi người; “first” là trước tiên.
Bình rời nhà trước mẹ.|Binh leaves home before his mother.|“Before” dùng để so thứ tự thời gian.
Hãy tìm việc Bình làm sau khi thức dậy.|Find what Binh does after he wakes up.|“After” chỉ việc xảy ra sau khi thức dậy.
Bình rửa mặt rồi đánh răng.|Binh washes his face and then brushes his teeth.|“And then” nối hai việc theo thứ tự.
Hãy chọn giờ mẹ Bình đến chỗ làm.|Choose the time Binh's mother gets to work.|“Gets to work” là đến nơi làm việc.
Bà ấy đến chỗ làm lúc bảy giờ rưỡi.|She gets to work at seven thirty.|“At seven thirty” chỉ giờ đến nơi làm việc.
Hai người có cùng đi xe buýt không?|Do they both take the bus?|“Both” hỏi cả hai người; “take the bus” là đi xe buýt.
Không, Bình đi bộ còn mẹ đi xe buýt.|No, Binh walks, and his mother takes the bus.|“And” nối hai cách đi khác nhau; “takes” đi với “mother”.
''',
    "a1-14-13": '''
Bạn làm gì sau giờ học?|What do you do after school?|“What do you do” hỏi thói quen; “after school” chỉ thời gian.
Tôi về nhà lúc ba giờ.|I get home at three.|“Get home” là về đến nhà; “at three” chỉ giờ.
Bạn có nghỉ ngơi không?|Do you take a break?|“Take a break” nghĩa là nghỉ một lát.
Có, tôi nghỉ khoảng mười phút.|Yes, I rest for about ten minutes.|“For about ten minutes” chỉ khoảng thời gian gần mười phút.
Sau đó bạn làm gì?|What do you do next?|“Next” hỏi hoạt động tiếp theo.
Tôi làm bài tập về nhà.|I do my homework.|“Do homework” là làm bài tập về nhà.
Tôi chơi bóng sau khi làm bài.|I play ball after I finish my homework.|“After” nối việc chơi với việc làm bài xong.
Bạn ăn tối lúc mấy giờ?|What time do you have dinner?|“What time” hỏi giờ; “have dinner” là ăn tối.
Tôi ăn tối lúc sáu giờ.|I have dinner at six.|“At six” đứng trước giờ ăn cụ thể.
Bạn làm gì sau bữa tối?|What do you do after dinner?|“After dinner” chỉ thời gian sau bữa ăn.
Tôi rửa bát cùng bố.|I wash the dishes with my father.|“Wash the dishes” là rửa bát; “with” chỉ người cùng làm.
Còn bạn làm gì vào buổi chiều?|And what do you do in the afternoon?|“In the afternoon” chỉ buổi chiều; “and” chuyển lượt hỏi.
Tôi đọc sách ở thư viện.|I read at the library.|“At the library” chỉ địa điểm đọc sách.
Tôi về nhà trước năm giờ.|I get home before five.|“Before five” nghĩa là trước năm giờ.
Buổi tối bạn có xem ti vi không?|Do you watch television in the evening?|“Do you” hỏi thói quen; “in the evening” chỉ buổi tối.
Thỉnh thoảng tôi xem phim với gia đình.|Sometimes I watch a movie with my family.|“Sometimes” chỉ tần suất thỉnh thoảng.
Bạn chuẩn bị gì cho ngày mai?|What do you prepare for tomorrow?|“For tomorrow” chỉ ngày được chuẩn bị.
Tôi chuẩn bị sách và đồng phục.|I prepare my books and uniform.|“And” nối hai món cần chuẩn bị.
Bạn đi ngủ lúc mấy giờ?|What time do you go to bed?|“Go to bed” là đi ngủ; “what time” hỏi giờ.
Tôi đi ngủ lúc chín giờ rưỡi.|I go to bed at nine thirty.|“At nine thirty” là lúc chín giờ ba mươi.
''',
    "a1-14-14": '''
Hãy viết câu hỏi về thói quen của Lan.|Write a question about Lan's routine.|“Lan's routine” là sinh hoạt thường ngày của Lan.
Lan làm gì vào buổi sáng?|What does Lan do in the morning?|“Does ... do” hỏi việc Lan thường làm; “in the morning” chỉ thời gian.
Lan thường đọc sách.|Lan usually reads.|“Usually” chỉ tần suất; “reads” đi với Lan số ít.
Hãy thêm từ “luôn luôn” vào câu.|Add the word “always” to the sentence.|“Add ... to” là thêm vào; “always” nghĩa là luôn luôn.
Lan luôn ăn sáng.|Lan always has breakfast.|“Always” đứng trước động từ chính “has”.
Hãy viết câu hỏi về bố của Lan.|Write a question about Lan's father.|“Lan's father” chỉ bố của Lan; “about” nêu chủ đề.
Bố Lan đi làm bằng cách nào?|How does Lan's father get to work?|“How” hỏi phương tiện; sau “does” dùng “get”.
Ông ấy thường đi xe buýt.|He usually takes the bus.|“Usually” chỉ thói quen; “takes the bus” là đi xe buýt.
Ông ấy thỉnh thoảng đi bộ.|He sometimes walks.|“Sometimes” là thỉnh thoảng; “walks” đi với “he”.
Hãy hỏi mẹ Lan làm gì buổi tối.|Ask what Lan's mother does in the evening.|“What ... does” trong câu gián tiếp giữ trật tự câu kể.
Mẹ Lan làm gì vào buổi tối?|What does Lan's mother do in the evening?|Sau “does” động từ chính giữ dạng “do”.
Bà ấy thường nấu bữa tối.|She usually cooks dinner.|“Usually” đứng trước động từ chính “cooks”.
Bà ấy hiếm khi xem ti vi.|She rarely watches television.|“Rarely” nghĩa là hiếm khi; “watches” đi với “she”.
Hãy viết một câu với từ “không bao giờ”.|Write a sentence with the word “never”.|“Never” nghĩa là không bao giờ.
Tôi không bao giờ đi học muộn.|I never arrive at school late.|“Never” đứng trước động từ chính; “late” là muộn.
Hãy hỏi bạn đi thư viện bao lâu một lần.|Ask how often your friend goes to the library.|“How often” hỏi tần suất; “goes” đi với “friend”.
Bạn đi thư viện bao lâu một lần?|How often do you go to the library?|“How often” đứng đầu câu hỏi về tần suất.
Tôi đi thư viện mỗi tuần một lần.|I go to the library once a week.|“Once a week” nghĩa là một lần mỗi tuần.
Em tôi chơi bóng hai lần một tuần.|My younger sibling plays ball twice a week.|“Twice a week” nghĩa là hai lần mỗi tuần.
Tôi luôn kiểm tra thời khóa biểu vào buổi tối.|I always check my timetable in the evening.|“Always” chỉ thói quen cố định; “in the evening” chỉ thời gian.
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
