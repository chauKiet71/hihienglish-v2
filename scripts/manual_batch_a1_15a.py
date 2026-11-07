import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from generate_lesson_sentences import load_catalog, validate

RAW = {
    "a1-14-15": '''
Chúng ta hãy lập lịch sinh hoạt cho ngày mai.|Let's make a schedule for tomorrow.|“Let's” rủ cùng làm; “for tomorrow” chỉ ngày cần lên lịch.
Bạn muốn thức dậy lúc mấy giờ?|What time do you want to wake up?|“What time” hỏi giờ; “want to wake up” hỏi dự định.
Tôi muốn thức dậy lúc sáu giờ.|I want to wake up at six.|“At six” chỉ giờ thức dậy.
Sau khi thức dậy, bạn làm gì?|What do you do after you wake up?|“After” hỏi việc xảy ra tiếp theo.
Tôi rửa mặt rồi đánh răng.|I wash my face and then brush my teeth.|“And then” nối hai hành động theo thứ tự.
Bạn ăn sáng lúc mấy giờ?|What time do you have breakfast?|“Have breakfast” là ăn sáng; “what time” hỏi giờ.
Tôi ăn sáng lúc sáu giờ rưỡi.|I have breakfast at six thirty.|“At six thirty” chỉ sáu giờ ba mươi.
Việc nào diễn ra trước: ăn sáng hay đi học?|Which comes first, breakfast or school?|“Which comes first” hỏi việc nào xảy ra trước.
Ăn sáng diễn ra trước khi đi học.|Breakfast comes before school.|“Before” chỉ thứ tự thời gian.
Tôi rời nhà lúc bảy giờ.|I leave home at seven.|“Leave home” nghĩa là rời nhà; “at seven” chỉ giờ.
Bạn học buổi sáng đến mấy giờ?|What time do your morning classes end?|“End” là kết thúc; “morning classes” là các tiết buổi sáng.
Các tiết buổi sáng kết thúc lúc mười hai giờ.|My morning classes end at twelve.|“Classes” số nhiều đi với “end”; “at twelve” chỉ giờ.
Tôi ăn trưa sau giờ học.|I have lunch after class.|“After class” chỉ sau giờ học; “have lunch” là ăn trưa.
Buổi chiều bạn làm gì?|What do you do in the afternoon?|“In the afternoon” chỉ buổi chiều.
Tôi làm bài tập rồi chơi bóng.|I do my homework and then play ball.|“And then” nêu thứ tự hai hoạt động.
Chúng ta ăn tối lúc sáu giờ nhé.|Let's have dinner at six.|“Let's” là lời rủ; “at six” chỉ giờ.
Sau bữa tối, tôi đọc sách.|After dinner, I read a book.|“After dinner” chỉ việc xảy ra sau bữa tối.
Bạn đi ngủ lúc mấy giờ?|What time do you go to bed?|“Go to bed” là đi ngủ; “what time” hỏi giờ.
Tôi đi ngủ lúc chín giờ.|I go to bed at nine.|“At nine” chỉ chín giờ.
Bây giờ lịch sinh hoạt của chúng ta đã xong.|Our schedule is ready now.|“Ready now” nghĩa là đã sẵn sàng lúc này.
''',
    "a1-15-01": '''
Sở thích của tôi là đọc sách.|My hobby is reading.|“Hobby” là sở thích; “reading” là hoạt động đọc sách.
Tôi đọc sách sau giờ học.|I read books after school.|“After school” chỉ thời gian; “books” số nhiều nói chung.
Em trai tôi thích vẽ tranh.|My younger brother likes drawing.|“Likes drawing” diễn tả sở thích vẽ.
Em ấy vẽ động vật.|He draws animals.|“Draws” đi với chủ ngữ “he” số ít.
Bạn tôi thích nghe nhạc.|My friend likes listening to music.|“Listen to music” là nghe nhạc; “likes” đi với chủ ngữ số ít.
Mẹ tôi thích làm vườn.|My mother likes gardening.|“Gardening” là làm vườn; “likes” nói sở thích.
Mẹ trồng hoa trong vườn.|She grows flowers in the garden.|“Grows” nghĩa là trồng; “in the garden” chỉ nơi.
Bố tôi thích nấu ăn.|My father likes cooking.|“Cooking” là nấu ăn; theo sau “likes” để nói sở thích.
Cuối tuần bố nấu món mới.|He cooks a new dish on weekends.|“On weekends” chỉ thời gian; “cooks” đi với “he”.
Chị tôi thích chụp ảnh.|My older sister likes taking photos.|“Taking photos” là chụp ảnh.
Chị ấy chụp ảnh những bông hoa.|She takes photos of flowers.|“Photos of” chỉ ảnh chụp gì.
Ông tôi thích câu cá.|My grandfather likes fishing.|“Fishing” là câu cá, một sở thích.
Tôi thích đạp xe.|I like cycling.|“Cycling” là đạp xe; “like” nói sở thích.
Bạn tôi thích chơi cờ.|My friend likes playing chess.|“Playing chess” là chơi cờ vua.
Em gái tôi thích nhảy múa.|My younger sister likes dancing.|“Dancing” là nhảy múa; theo sau “likes”.
Chúng tôi thích xem phim.|We like watching movies.|“Watching movies” là xem phim; “we” đi với “like”.
Tôi thích làm đồ thủ công.|I like making crafts.|“Making crafts” là làm đồ thủ công.
Bạn thích trò chơi điện tử không?|Do you like video games?|“Do you like” hỏi sở thích; “video games” là trò chơi điện tử.
Sở thích của bạn là gì?|What is your hobby?|“What” hỏi tên sở thích; “your hobby” là sở thích của bạn.
Tôi có nhiều sở thích khác nhau.|I have many different hobbies.|“Hobbies” là số nhiều của “hobby”; “many” đi với danh từ số nhiều.
''',
    "a1-15-02": '''
Tôi thích đọc truyện vào buổi tối.|I like reading stories in the evening.|“Like reading” nói sở thích; “in the evening” chỉ thời gian.
Tôi thích vẽ những ngôi nhà.|I like drawing houses.|“Like drawing” nói thích vẽ; “houses” số nhiều nói chung.
Tôi thích nghe nhạc sau giờ học.|I like listening to music after school.|“Listen to” là nghe; “after school” chỉ thời gian.
Tôi thích hát cùng bạn bè.|I like singing with my friends.|“With my friends” chỉ người cùng hát.
Tôi thích chơi bóng đá vào Chủ nhật.|I like playing soccer on Sundays.|“On Sundays” nói thói quen vào các ngày Chủ nhật.
Tôi thích đi bộ trong công viên.|I like walking in the park.|“Walking in the park” là đi bộ trong công viên.
Tôi thích bơi khi trời nóng.|I like swimming when it's hot.|“When” chỉ tình huống; “swimming” là bơi.
Tôi thích đạp xe với bố.|I like cycling with my father.|“With my father” chỉ người đi cùng.
Tôi thích học từ tiếng Anh mới.|I like learning new English words.|“New English words” là các từ tiếng Anh mới.
Tôi thích làm bánh với mẹ.|I like baking with my mother.|“Baking” là làm bánh bằng cách nướng.
Tôi thích chụp ảnh gia đình.|I like taking family photos.|“Taking photos” là chụp ảnh; “family” nêu loại ảnh.
Tôi thích chăm sóc cây.|I like taking care of plants.|“Taking care of” nghĩa là chăm sóc.
Tôi không thích chạy dưới trời nóng.|I don't like running in the heat.|“Don't like” phủ định sở thích; “in the heat” là trong trời nóng.
Tôi thích chơi cờ hơn chơi bài.|I prefer playing chess to playing cards.|“Prefer A to B” nghĩa là thích A hơn B.
Tôi thích đọc sách ở thư viện.|I like reading at the library.|“At the library” chỉ nơi đọc sách.
Tôi thích thử một sở thích mới.|I like trying a new hobby.|“Trying” là thử; “a new hobby” là một sở thích mới.
Tôi thích chơi cùng em trai.|I like playing with my younger brother.|“With” chỉ người cùng chơi.
Tôi thích xem phim hoạt hình.|I like watching cartoons.|“Cartoons” là phim hoạt hình; “like watching” nêu sở thích.
Tôi thích nghỉ ngơi sau khi vận động.|I like resting after exercise.|“After exercise” chỉ thời gian sau vận động.
Tôi thích dành thời gian với gia đình.|I like spending time with my family.|“Spending time with” nghĩa là dành thời gian bên ai.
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
