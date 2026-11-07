import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-15-09": '''
Cuối tuần là khoảng thời gian tôi yêu thích.|The weekend is my favorite time.|“Favorite time” là khoảng thời gian yêu thích; “the weekend” là cuối tuần.
Tôi thường dậy muộn hơn vào thứ Bảy.|I usually get up later on Saturdays.|“Usually” chỉ thói quen; “later” là muộn hơn.
Tôi ăn sáng cùng gia đình.|I have breakfast with my family.|“Have breakfast” là ăn sáng; “with” chỉ người cùng ăn.
Sau bữa sáng, tôi đạp xe ra công viên.|After breakfast, I cycle to the park.|“After breakfast” chỉ thời gian; “cycle to” là đạp xe đến.
Bạn thân của tôi gặp tôi ở cổng công viên.|My best friend meets me at the park gate.|“Meets” đi với chủ ngữ số ít; “at” chỉ nơi gặp.
Chúng tôi chơi cầu lông dưới bóng cây.|We play badminton in the shade of the trees.|“In the shade of” là dưới bóng mát của cây.
Tôi thích vận động ngoài trời.|I like exercising outdoors.|“Exercising outdoors” là vận động ngoài trời.
Trưa thứ Bảy, chúng tôi ăn cơm ở nhà.|We have lunch at home on Saturday.|“Have lunch” là ăn trưa; “at home” chỉ nơi.
Buổi chiều tôi đọc truyện tranh.|In the afternoon, I read comics.|“Comics” là truyện tranh; “in the afternoon” chỉ thời gian.
Em trai ngồi đọc cùng tôi.|My younger brother reads with me.|“Reads” đi với chủ ngữ số ít; “with me” là cùng tôi.
Tối thứ Bảy, cả nhà xem phim.|On Saturday evening, the whole family watches a movie.|“The whole family” là cả nhà; “watches” đi với chủ ngữ số ít.
Chúng tôi chọn một bộ phim vui.|We choose a funny movie.|“Funny” tả bộ phim vui; “a movie” là một bộ phim.
Chủ nhật tôi đến thăm ông bà.|On Sunday, I visit my grandparents.|“On Sunday” chỉ ngày; “visit” là đến thăm.
Ông dạy tôi chơi cờ.|My grandfather teaches me to play chess.|“Teaches me to” nghĩa là dạy tôi làm gì.
Bà làm bánh cho chúng tôi.|My grandmother bakes a cake for us.|“For us” chỉ người nhận bánh.
Tôi giúp bà rửa bát.|I help her wash the dishes.|Sau “help” có thể dùng động từ nguyên mẫu “wash”.
Chiều Chủ nhật tôi chuẩn bị sách vở.|On Sunday afternoon, I prepare my schoolbooks.|“Prepare” là chuẩn bị; “schoolbooks” là sách học.
Tôi đi ngủ sớm vào tối Chủ nhật.|I go to bed early on Sunday night.|“On Sunday night” chỉ tối Chủ nhật; “early” là sớm.
Tôi thích cuối tuần này vì được ở bên gia đình.|I like this weekend because I spend time with my family.|“Because” nêu lý do; “spend time with” là ở bên.
Cuối tuần tôi có thời gian vui chơi và nghỉ ngơi.|On weekends, I have time to play and rest.|“Have time to” nghĩa là có thời gian để làm việc gì; “and” nối hai hoạt động.
''',
    "a1-15-10": '''
Trường tôi có câu lạc bộ đọc sách.|My school has a reading club.|“Reading club” là câu lạc bộ đọc sách; “has” đi với “school”.
Tôi tham gia câu lạc bộ vào thứ Tư.|I go to the club on Wednesdays.|“On Wednesdays” chỉ thói quen vào các thứ Tư.
Chúng tôi đọc truyện ngắn cùng nhau.|We read short stories together.|“Together” là cùng nhau; “short stories” là truyện ngắn.
Mỗi người chọn một cuốn sách.|Each person chooses a book.|“Each person” là số ít nên động từ thêm “es”: “chooses”.
Tôi kể cho các bạn nghe về sách của mình.|I tell the group about my book.|“Tell ... about” là kể cho ai nghe về việc gì.
Tôi thích câu lạc bộ vì có nhiều sách.|I like the club because it has many books.|“Because” nêu lý do; “it” thay cho câu lạc bộ.
Bạn tôi tham gia câu lạc bộ bóng đá.|My friend is in the soccer club.|“Is in” chỉ tham gia một câu lạc bộ.
Các bạn ấy tập vào thứ Sáu.|They practice on Fridays.|“On Fridays” là vào các thứ Sáu; “practice” là tập luyện.
Đội bóng gặp nhau ở sân trường.|The team meets on the school field.|“Meets” đi với “the team” số ít; “on the field” chỉ nơi.
Chị tôi thích câu lạc bộ Mĩ thuật.|My older sister likes the art club.|“Art club” là câu lạc bộ Mĩ thuật; “likes” đi với chủ ngữ số ít.
Chị vẽ tranh cùng các bạn.|She draws pictures with her friends.|“With her friends” chỉ người làm cùng.
Em gái tôi tham gia câu lạc bộ Âm nhạc.|My younger sister is in the music club.|“Is in” nghĩa là tham gia; “music club” là câu lạc bộ Âm nhạc.
Em ấy tập hát vào buổi chiều.|She practices singing in the afternoon.|“Practices singing” là tập hát; “in the afternoon” chỉ thời gian.
Bạn thích câu lạc bộ nào?|Which club do you like?|“Which club” hỏi chọn một câu lạc bộ.
Tôi thích câu lạc bộ cầu lông.|I like the badminton club.|“Badminton club” là câu lạc bộ cầu lông.
Chúng tôi chơi trong nhà thi đấu.|We play in the sports hall.|“In the sports hall” chỉ địa điểm trong nhà.
Câu lạc bộ bắt đầu lúc bốn giờ.|The club starts at four.|“Starts” đi với “the club” số ít; “at four” chỉ giờ.
Giáo viên hướng dẫn chúng tôi.|A teacher guides us.|“Guides us” là hướng dẫn chúng tôi.
Tôi quen thêm bạn mới ở câu lạc bộ.|I make new friends at the club.|“Make new friends” nghĩa là kết bạn mới.
Tôi mong đến buổi sinh hoạt tuần sau.|I look forward to next week's meeting.|“Look forward to” là mong chờ; “next week's” chỉ tuần sau.
''',
    "a1-15-11": '''
Tôi nghe thấy từ “reading”.|I hear the word “reading”.|“Reading” là hoạt động đọc sách; “the word” giới thiệu từ nghe được.
Người nói thích đọc truyện.|The speaker likes reading stories.|“Likes reading” diễn tả sở thích của người nói.
Tôi nghe thấy từ “drawing”.|I hear the word “drawing”.|“Drawing” nghĩa là vẽ tranh.
Em gái người nói thích vẽ.|The speaker's younger sister likes drawing.|“Speaker's” chỉ sở hữu; “likes” đi với chủ ngữ số ít.
Tôi nghe thấy cụm từ “listening to music”.|I hear the phrase “listening to music”.|“Listen to music” là nghe nhạc; “phrase” là cụm từ.
Người nói nghe nhạc mỗi tối.|The speaker listens to music every evening.|“Every evening” chỉ thói quen; “listens” đi với chủ ngữ số ít.
Tôi nghe thấy từ “swimming”.|I hear the word “swimming”.|“Swimming” nghĩa là bơi lội.
Bạn ấy thích bơi vào mùa hè.|The person likes swimming in summer.|“In summer” chỉ mùa; “likes swimming” là thích bơi.
Tôi nghe thấy từ “cycling”.|I hear the word “cycling”.|“Cycling” là hoạt động đạp xe.
Người nói đạp xe với bố.|The speaker cycles with their father.|“With their father” chỉ người đi cùng.
Tôi nghe thấy cụm từ “playing chess”.|I hear the phrase “playing chess”.|“Playing chess” nghĩa là chơi cờ vua.
Ông của người nói thích chơi cờ.|The speaker's grandfather likes playing chess.|“Likes playing” diễn tả sở thích; “grandfather” là ông.
Tôi nghe thấy từ “gardening”.|I hear the word “gardening”.|“Gardening” là làm vườn.
Mẹ người nói thích trồng hoa.|The speaker's mother likes growing flowers.|“Likes growing” là thích trồng; “flowers” là hoa.
Tôi nghe thấy từ “cooking”.|I hear the word “cooking”.|“Cooking” là nấu ăn.
Bố người nói thích nấu ăn.|The speaker's father likes cooking.|“Likes cooking” diễn tả sở thích nấu ăn.
Tôi nghe thấy cụm từ “taking photos”.|I hear the phrase “taking photos”.|“Taking photos” là chụp ảnh.
Chị người nói chụp ảnh động vật.|The speaker's sister takes photos of animals.|“Photos of” nêu đối tượng được chụp.
Hãy chọn hình có người đang đọc.|Choose the picture of someone reading.|“Someone reading” chỉ người đang đọc trong hình.
Hãy viết sở thích của người nói.|Write down the speaker's hobby.|“Write down” là ghi lại; “speaker's hobby” là sở thích người nói.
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
