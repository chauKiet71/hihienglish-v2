import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-14-03": '''
Tôi đi học vào các ngày trong tuần.|I go to school on weekdays.|“Go to school” là đi học; “on weekdays” chỉ các ngày trong tuần.
Tôi rời nhà lúc bảy giờ.|I leave home at seven.|“Leave home” là rời nhà; “at” đứng trước giờ.
Bạn đi học bằng cách nào?|How do you get to school?|“How” hỏi phương tiện hoặc cách đi; “get to school” là đến trường.
Tôi đi bộ đến trường.|I walk to school.|“Walk to” chỉ đi bộ đến một nơi.
Em gái tôi đi xe đạp.|My younger sister rides a bicycle.|“Rides” đi với chủ ngữ số ít; “a bicycle” là xe đạp.
Bố đưa em ấy đến trường khi trời mưa.|My father takes her to school when it rains.|“Takes ... to” là đưa ai đến nơi nào; “when” chỉ lúc mưa.
Mẹ tôi đi làm bằng xe buýt.|My mother goes to work by bus.|“By bus” chỉ phương tiện đi lại; “goes” đi với chủ ngữ số ít.
Mẹ làm việc ở bệnh viện.|She works at a hospital.|“Works at” nêu nơi làm việc.
Bố tôi lái xe đi làm.|My father drives to work.|“Drives to work” là lái xe đi làm.
Bố bắt đầu làm lúc tám giờ.|He starts work at eight.|“Starts work” là bắt đầu làm việc; “at eight” chỉ giờ.
Trường tôi ở gần nhà.|My school is near my home.|“Near” nghĩa là gần.
Vì thế tôi không cần đi xe buýt.|So I don't need to take the bus.|“So” chỉ kết quả; “don't need to” là không cần.
Bạn có đến trường đúng giờ không?|Do you get to school on time?|“On time” nghĩa là đúng giờ; “do you” hỏi thói quen.
Có, tôi thường đến sớm.|Yes, I usually arrive early.|“Usually” chỉ tần suất; “early” là sớm.
Tôi gặp bạn ở cổng trường.|I meet my friends at the school gate.|“At the school gate” chỉ địa điểm gặp.
Sau giờ học, tôi đi bộ về nhà.|After school, I walk home.|“Walk home” là đi bộ về nhà; không cần “to” trước “home”.
Mẹ tôi về nhà lúc sáu giờ.|My mother gets home at six.|“Gets home” nghĩa là về đến nhà.
Hôm nay bố đi làm muộn.|My father goes to work late today.|“Late” chỉ đi muộn; “today” là hôm nay.
Ngày mai tôi sẽ đi học bằng xe đạp.|I'll ride my bicycle to school tomorrow.|“I'll” nói kế hoạch; “ride ... to” là đạp xe đến nơi.
Chúng tôi luôn nhìn đường khi đi học.|We always watch the road on our way to school.|“On our way to school” là trên đường đến trường.
''',
    "a1-14-04": '''
Buổi sáng tôi thức dậy sớm.|I wake up early in the morning.|“In the morning” chỉ buổi sáng; “wake up” là thức dậy.
Tôi ra khỏi giường lúc sáu giờ.|I get out of bed at six.|“Get out of bed” là ra khỏi giường; “at six” chỉ giờ.
Tôi mở cửa sổ phòng ngủ.|I open my bedroom window.|“Open” là mở; “bedroom window” là cửa sổ phòng ngủ.
Sau đó tôi đi vào phòng tắm.|Then I go into the bathroom.|“Then” chỉ bước tiếp theo; “into” chỉ chuyển động vào trong.
Tôi rửa mặt bằng nước mát.|I wash my face with cool water.|“With” chỉ thứ dùng để rửa; “cool” là mát.
Tôi đánh răng sau khi rửa mặt.|I brush my teeth after washing my face.|“After washing” chỉ việc đánh răng diễn ra sau khi rửa mặt.
Tôi chải tóc trước gương.|I comb my hair in front of the mirror.|“In front of” nghĩa là trước gương; “comb” là chải.
Tôi mặc đồng phục học sinh.|I put on my school uniform.|“Put on” nhấn mạnh hành động mặc vào.
Tôi gấp chăn trên giường.|I fold my blanket on the bed.|“Fold” là gấp; “on the bed” chỉ vị trí.
Mẹ gọi tôi xuống ăn sáng.|My mother calls me down for breakfast.|“Calls me down” là gọi tôi xuống; “for breakfast” chỉ bữa sáng.
Tôi ăn bánh mì và trứng.|I have bread and eggs.|“Have” trong ngữ cảnh bữa ăn nghĩa là ăn; “and” nối món.
Tôi uống một cốc sữa.|I drink a glass of milk.|“A glass of” chỉ một cốc sữa.
Sau bữa sáng, tôi rửa cốc.|After breakfast, I wash my glass.|“After breakfast” chỉ thứ tự thời gian.
Tôi kiểm tra cặp sách.|I check my schoolbag.|“Check” là kiểm tra; “schoolbag” là cặp sách.
Tôi bỏ sách Toán vào cặp.|I put my math book in my bag.|“Put ... in” là đặt vật vào trong cặp.
Tôi nhìn đồng hồ.|I look at the clock.|“Look at” là nhìn vào; “the clock” là đồng hồ cụ thể.
Bây giờ là bảy giờ kém mười.|It's ten to seven now.|“Ten to seven” là sáu giờ năm mươi, tức bảy giờ kém mười.
Tôi chào bố mẹ trước khi đi.|I say goodbye to my parents before I leave.|“Before I leave” chỉ việc chào xảy ra trước lúc đi.
Tôi đi bộ đến trường với bạn.|I walk to school with my friend.|“With my friend” chỉ người đi cùng.
Buổi sáng của tôi bắt đầu như vậy.|That's how my morning begins.|“That's how” giới thiệu cách diễn ra; “begins” là bắt đầu.
''',
    "a1-14-05": '''
Buổi chiều tôi học Mĩ thuật.|I have art in the afternoon.|“In the afternoon” chỉ buổi chiều; “have art” là có tiết Mĩ thuật.
Giờ học kết thúc lúc ba giờ.|School ends at three.|“Ends” đi với chủ ngữ số ít “school”; “at three” chỉ giờ.
Tôi đi bộ về nhà sau giờ học.|I walk home after school.|“Walk home” là đi bộ về nhà; “after school” chỉ thời gian.
Tôi ăn một quả chuối khi về đến nhà.|I eat a banana when I get home.|“When” chỉ lúc về nhà; “get home” không cần “to”.
Tôi uống nước vì tôi khát.|I drink water because I'm thirsty.|“Because” nêu lý do; “thirsty” là khát.
Tôi nghỉ ngơi một lúc.|I rest for a while.|“For a while” nghĩa là trong một lúc.
Sau đó tôi làm bài tập về nhà.|Then I do my homework.|“Then” nối hoạt động tiếp theo; “do homework” là làm bài tập.
Em trai tôi chơi bóng ngoài sân.|My younger brother plays ball in the yard.|“Plays” đi với chủ ngữ số ít; “in the yard” chỉ nơi chơi.
Mẹ tôi về nhà lúc năm giờ.|My mother gets home at five.|“Gets home” là về đến nhà; “at five” chỉ giờ.
Tôi giúp mẹ dọn bàn.|I help my mother set the table.|“Help ... set” là giúp ai dọn hoặc bày bàn ăn.
Thỉnh thoảng tôi đọc sách vào buổi chiều.|Sometimes I read in the afternoon.|“Sometimes” chỉ việc không xảy ra mỗi ngày.
Tôi đọc một chương ngắn.|I read a short chapter.|“A short chapter” là một chương ngắn.
Bạn tôi gọi điện cho tôi sau giờ học.|My friend calls me after school.|“Calls me” là gọi điện cho tôi trong ngữ cảnh này.
Chúng tôi nói về bài tập Toán.|We talk about our math homework.|“Talk about” là nói chuyện về một chủ đề.
Tôi tưới cây lúc bốn giờ.|I water the plants at four.|“Water” ở đây là động từ tưới; “at four” chỉ giờ.
Bố tôi đi làm về vào cuối buổi chiều.|My father gets home from work in the late afternoon.|“Gets home from work” là đi làm về; “late afternoon” là cuối chiều.
Chúng tôi cùng chuẩn bị bữa tối.|We prepare dinner together.|“Together” nghĩa là cùng nhau; “prepare dinner” là chuẩn bị bữa tối.
Trước bữa tối, tôi cất đồ chơi.|Before dinner, I put away my toys.|“Put away” nghĩa là cất gọn; “before dinner” chỉ thời gian.
Buổi chiều của tôi khá bận.|My afternoons are quite busy.|“Afternoons” số nhiều nói chung về các buổi chiều; “quite” là khá.
Tôi thích khoảng thời gian chơi với em trai.|I like the time I spend playing with my younger brother.|“The time I spend” chỉ khoảng thời gian tôi dành cho việc chơi.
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
